package main

import (
	"context"
	"flag"
	"log"
	"net/http"
	"os/signal"
	"sync"
	"syscall"
	"time"

	"github.com/gopcua/opcua"
	"github.com/gopcua/opcua/ua"
	"github.com/prometheus/client_golang/prometheus"
	"github.com/prometheus/client_golang/prometheus/promhttp"

	"github.com/usuario/timescale-opcua-exporter/internal/config"
	"github.com/usuario/timescale-opcua-exporter/internal/metrics"
)

var (
	cfgPath = flag.String("config", "config.yaml", "Ruta archivo YAML de configuración")
	listen  = flag.String("listen", ":9100", "Dirección para exponer /metrics")
)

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

	// Inicializa gauges para cada tag - ahora cada uno tiene su propio gauge
	for _, t := range cfg.Tags {
		labels := prometheus.Labels{
			"ingenio": t.Ingenio,
			"proceso": t.Proceso,
			"unidad":  t.Unidad,
		}
		exp.Ensure(t.NodeID, t.Alias, labels)
	}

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
	jobs := make(chan string)

	for i := 0; i < cfg.WorkerPool; i++ {
		wg.Add(1)
		go func(id int) {
			defer wg.Done()
			for nodeID := range jobs {
				start := time.Now()
				if err := readAndSet(ctx, cfg, nodeID, exp); err != nil {
					errorsTotal.Inc()
					// Solo loguear errores críticos, no cada error individual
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
			// refresh config si expirada (placeholder: recargar archivo)
			if cfg.Expired() {
				if newCfg, err := config.Load(*cfgPath); err == nil {
					cfg = newCfg
					// Config recargada silenciosamente
				}
			}
			for _, t := range cfg.Tags {
				jobs <- t.NodeID // Bloquear hasta que haya espacio (NO saltar nodos)
			}
			scrapesTotal.Inc()
		}
	}

	close(jobs)
	wg.Wait()
	log.Println("Exportador detenido")
}

func readAndSet(ctx context.Context, cfg *config.Config, nodeID string, exp *metrics.Exporter) error {
	ctxTO, cancel := context.WithTimeout(ctx, time.Duration(cfg.OPCUATimeout)*time.Second)
	defer cancel()

	// Una conexión por lectura: se puede optimizar manteniendo sesión persistente y servicios ReadRequest batch.
	// Para simplificar primera versión: abrir/cerrar (más costo pero más simple). Luego se puede refactorizar.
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
		// intentar convertir si es int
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
		default:
			// tipo no soportado, ignorar sin error fatal
			return nil
		}
	}
	exp.Set(nodeID, f)
	return nil
}
