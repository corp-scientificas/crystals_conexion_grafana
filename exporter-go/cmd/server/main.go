package main

import (
	"context"
	"flag"
	"log"
	"net/http"
	"os/signal"
	"strconv"
	"strings"
	"sync"
	"syscall"
	"time"

	"github.com/gopcua/opcua"
	"github.com/gopcua/opcua/ua"
	_ "github.com/lib/pq"
	"github.com/prometheus/client_golang/prometheus"
	"github.com/prometheus/client_golang/prometheus/promhttp"

	"github.com/usuario/timescale-opcua-exporter/internal/config"
	"github.com/usuario/timescale-opcua-exporter/internal/metrics"
)

var (
	cfgPath = flag.String("config", "config.yaml", "Ruta archivo YAML de configuración")
	listen  = flag.String("listen", ":9100", "Dirección para exponer /metrics")
)

// Cache de calibration_id por ingenio
type CalibrationCache struct {
	mu    sync.RWMutex
	cache map[string]string // key: ingenio, value: calibration_id como string
}

func NewCalibrationCache() *CalibrationCache {
	return &CalibrationCache{
		cache: make(map[string]string),
	}
}

func (c *CalibrationCache) Get(ingenio string) string {
	c.mu.RLock()
	defer c.mu.RUnlock()
	return c.cache[ingenio]
}

func (c *CalibrationCache) Set(ingenio string, calibrationID string) {
	c.mu.Lock()
	defer c.mu.Unlock()
	c.cache[ingenio] = calibrationID
}

// SetAndCheckChange actualiza el cache y retorna (oldValue, changed)
func (c *CalibrationCache) SetAndCheckChange(ingenio string, calibrationID string) (string, bool) {
	c.mu.Lock()
	defer c.mu.Unlock()
	oldValue := c.cache[ingenio]
	changed := oldValue != "" && oldValue != calibrationID
	c.cache[ingenio] = calibrationID
	return oldValue, changed
}

func main() {
	flag.Parse()

	ctx, cancel := signal.NotifyContext(context.Background(), syscall.SIGINT, syscall.SIGTERM)
	defer cancel()

	reg := prometheus.NewRegistry()

	// Métricas internas
	scrapesTotal := prometheus.NewCounter(prometheus.CounterOpts{Name: "exporter_scrapes_total", Help: "Total de scrapes realizados"})
	errorsTotal := prometheus.NewCounter(prometheus.CounterOpts{Name: "exporter_errors_total", Help: "Errores en lecturas OPC UA"})
	latencyHist := prometheus.NewHistogram(prometheus.HistogramOpts{Name: "exporter_latency_seconds", Help: "Latencia de lecturas", Buckets: prometheus.DefBuckets})
	reg.MustRegister(scrapesTotal, errorsTotal, latencyHist)

	cfg, err := config.Load(*cfgPath)
	if err != nil {
		log.Fatalf("error cargando config: %v", err)
	}

	exp := metrics.NewExporter("", reg)
	
	// Cache de calibration_id por ingenio
	calibrationCache := NewCalibrationCache()

	// Inicializar gauges para tags estáticos del config
	for _, t := range cfg.Tags {
		labels := prometheus.Labels{
			"ingenio": t.Ingenio,
			"proceso": t.Proceso,
			"unidad":  t.Unidad,
		}
		exp.Ensure(t.NodeID, t.Alias, labels)
	}
	log.Printf("✅ Inicializados %d tags estáticos desde config", len(cfg.Tags))

	// HTTP server
	http.Handle("/metrics", promhttp.HandlerFor(reg, promhttp.HandlerOpts{}))
	go func() {
		log.Printf("Exporter escuchando en %s /metrics", *listen)
		if err := http.ListenAndServe(*listen, nil); err != nil && err != http.ErrServerClosed {
			log.Fatalf("error servidor http: %v", err)
		}
	}()

	// Worker pool
	wg := &sync.WaitGroup{}
	jobs := make(chan string, 1000)

	for i := 0; i < cfg.WorkerPool; i++ {
		wg.Add(1)
		go func(id int) {
			defer wg.Done()
			for nodeID := range jobs {
				start := time.Now()
				if err := readAndSet(ctx, cfg, nodeID, exp, calibrationCache); err != nil {
					errorsTotal.Inc()
				} else {
					latencyHist.Observe(time.Since(start).Seconds())
				}
			}
		}(i)
	}

	readTicker := time.NewTicker(time.Duration(cfg.ReadInterval) * time.Second)
	defer readTicker.Stop()

loop:
	for {
		select {
		case <-ctx.Done():
			break loop
		case <-readTicker.C:
			// Primero leer todos los analysis_results_calibration_id para actualizar el cache
			for _, t := range cfg.Tags {
				if strings.Contains(t.Alias, "_analysis_results_calibration_id") {
					jobs <- t.NodeID
				}
			}
			
			// Esperar un poco para que se actualicen los calibration_id
			time.Sleep(100 * time.Millisecond)
			
			// Luego leer tags estáticos normales
			for _, t := range cfg.Tags {
				if !strings.Contains(t.Alias, "_analysis_results_calibration_id") {
					jobs <- t.NodeID
				}
			}

			scrapesTotal.Inc()
		}
	}

	close(jobs)
	wg.Wait()
	log.Println("Exportador detenido")
}

func readAndSet(ctx context.Context, cfg *config.Config, nodeID string, exp *metrics.Exporter, calibrationCache *CalibrationCache) error {
	ctxTO, cancel := context.WithTimeout(ctx, time.Duration(cfg.OPCUATimeout)*time.Second)
	defer cancel()

	c, err := opcua.NewClient(cfg.OPCUAEndpoint, opcua.SecurityMode(ua.MessageSecurityModeNone))
	if err != nil {
		return err
	}
	if err := c.Connect(ctxTO); err != nil {
		return err
	}
	defer c.Close(ctxTO)

	n := c.Node(ua.MustParseNodeID(nodeID))
	val, err := n.Value(ctxTO)
	if err != nil {
		return err
	}

	f, ok := val.Value().(float64)
	if !ok {
		switch v := val.Value().(type) {
		case int:
			f = float64(v)
		case int32:
			f = float64(v)
		case int64:
			f = float64(v)
		case uint32:
			f = float64(v)
		case uint64:
			f = float64(v)
		case float32:
			f = float64(v)
		case string:
			if parsed, err := strconv.ParseFloat(v, 64); err == nil {
				f = parsed
			} else {
				return nil
			}
		default:
			return nil
		}
	}
	
	// Extraer ingenio del nodeID (formato: ns=2;s=ingenio.tabla.campo)
	ingenio := extractIngenioFromNodeID(nodeID)
	
	// Si es un calibration_id, actualizar el cache
	if strings.Contains(nodeID, ".analysis_results.calibration_id") {
		calibrationIDStr := strconv.FormatInt(int64(f), 10)
		oldCalibrationID, changed := calibrationCache.SetAndCheckChange(ingenio, calibrationIDStr)
		
		// Si cambió el calibration_id, resetear las métricas GaugeVec para este ingenio
		if changed {
			exp.ResetCalibrationMetrics(ingenio, oldCalibrationID)
			log.Printf("🔄 [%s] Calibration cambió: %s → %s (series antiguas eliminadas)", ingenio, oldCalibrationID, calibrationIDStr)
		}
		
		// También escribir como gauge normal para referencia
		exp.Set(nodeID, f)
		return nil
	}
	
	// Si es una métrica de analysis_results (excepto calibration_id/name), usar label dinámico
	if exp.IsGaugeVec(nodeID) {
		calibrationID := calibrationCache.Get(ingenio)
		if calibrationID == "" {
			calibrationID = "0" // Default si no hay calibration_id aún
		}
		exp.SetWithLabel(nodeID, f, calibrationID)
	} else {
		// Métrica normal
		exp.Set(nodeID, f)
	}
	
	return nil
}

// extractIngenioFromNodeID extrae el nombre del ingenio del nodeID
// Formato esperado: ns=2;s=ingenio.tabla.campo
func extractIngenioFromNodeID(nodeID string) string {
	parts := strings.Split(nodeID, ";s=")
	if len(parts) != 2 {
		return ""
	}
	
	pathParts := strings.Split(parts[1], ".")
	if len(pathParts) < 1 {
		return ""
	}
	
	return pathParts[0]
}
