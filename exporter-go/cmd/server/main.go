package main

import (
	"context"
	"database/sql"
	"flag"
	"fmt"
	"log"
	"net/http"
	"os"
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

// Tablas de parametrización para descubrimiento dinámico
var parametrizationTables = []string{
	"crystals_data_parametrization",
	"crystals_data_parametrization_ma",
	"crystals_data_parametrization_cv",
	"crystals_data_parametrization_nw_params",
	"laboratory_parametrization",
	"laboratory_calculated_refino_parametrization",
	"laboratory_calculated_masa_a_parametrization",
	"laboratory_calculated_masa_b_parametrization",
	"laboratory_calculated_masa_c_parametrization",
}

// ParametrizationNode representa un nodo dinámico
type ParametrizationNode struct {
	NodeID    string
	Ingenio   string
	Tabla     string
	Parameter string
	Categoria string
	Tipo      string // "from" o "to"
	Alias     string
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
	dynamicNodesGauge := prometheus.NewGauge(prometheus.GaugeOpts{Name: "exporter_dynamic_nodes_total", Help: "Total de nodos dinámicos descubiertos"})
	reg.MustRegister(scrapesTotal, errorsTotal, latencyHist, dynamicNodesGauge)

	cfg, err := config.Load(*cfgPath)
	if err != nil {
		log.Fatalf("error cargando config: %v", err)
	}

	exp := metrics.NewExporter("", reg)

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

	// Variables para descubrimiento dinámico
	var db *sql.DB
	dynamicNodes := make(map[string]*ParametrizationNode)
	var mu sync.RWMutex

	// Inicializar descubrimiento dinámico si está habilitado
	if cfg.DynamicDiscovery && cfg.DatabaseURL != "" {
		dbURL := cfg.DatabaseURL
		if envURL := os.Getenv("DATABASE_URL"); envURL != "" {
			dbURL = envURL
		}

		db, err = sql.Open("postgres", dbURL)
		if err != nil {
			log.Printf("⚠️  Warning: descubrimiento dinámico deshabilitado: %v", err)
		} else {
			defer db.Close()

			if err := db.Ping(); err != nil {
				log.Printf("⚠️  Warning: no se puede conectar a BD: %v", err)
			} else {
				log.Printf("🔍 Descubrimiento dinámico habilitado")

				// Descubrir nodos inmediatamente
				discovered := discoverDynamicNodes(db)
				mu.Lock()
				dynamicNodes = discovered
				mu.Unlock()

				// Crear gauges para nodos dinámicos
				for _, node := range dynamicNodes {
					labels := prometheus.Labels{
						"ingenio":   node.Ingenio,
						"proceso":   "parametrizacion",
						"tabla":     node.Tabla,
						"parameter": node.Parameter,
						"categoria": node.Categoria,
						"tipo":      node.Tipo,
						"unidad":    "value",
					}
					exp.Ensure(node.NodeID, node.Alias, labels)
				}

				log.Printf("✅ Descubiertos %d nodos dinámicos de parametrización", len(dynamicNodes))
				dynamicNodesGauge.Set(float64(len(dynamicNodes)))

				// Actualizar dinámicamente cada minuto
				discoveryInterval := 60 * time.Second
				if cfg.DiscoveryInterval > 0 {
					discoveryInterval = time.Duration(cfg.DiscoveryInterval) * time.Second
				}

				go func() {
					ticker := time.NewTicker(discoveryInterval)
					defer ticker.Stop()

					for {
						select {
						case <-ctx.Done():
							return
						case <-ticker.C:
							newNodes := discoverDynamicNodes(db)
							mu.Lock()

							// Detectar nuevos nodos
							addedCount := 0
							for nodeID, node := range newNodes {
								if _, exists := dynamicNodes[nodeID]; !exists {
									labels := prometheus.Labels{
										"ingenio":   node.Ingenio,
										"proceso":   "parametrizacion",
										"tabla":     node.Tabla,
										"parameter": node.Parameter,
										"categoria": node.Categoria,
										"tipo":      node.Tipo,
										"unidad":    "value",
									}
									exp.Ensure(node.NodeID, node.Alias, labels)
									addedCount++
								}
							}

							dynamicNodes = newNodes
							mu.Unlock()

							if addedCount > 0 {
								log.Printf("🆕 Descubiertos %d nuevos nodos dinámicos", addedCount)
							}
							dynamicNodesGauge.Set(float64(len(newNodes)))
						}
					}
				}()
			}
		}
	} else {
		log.Printf("ℹ️  Descubrimiento dinámico deshabilitado")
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
	jobs := make(chan string, 1000)

	for i := 0; i < cfg.WorkerPool; i++ {
		wg.Add(1)
		go func(id int) {
			defer wg.Done()
			for nodeID := range jobs {
				start := time.Now()
				if err := readAndSet(ctx, cfg, nodeID, exp); err != nil {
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
			// Leer tags estáticos
			for _, t := range cfg.Tags {
				jobs <- t.NodeID
			}

			// Leer tags dinámicos
			mu.RLock()
			for nodeID := range dynamicNodes {
				jobs <- nodeID
			}
			mu.RUnlock()

			scrapesTotal.Inc()
		}
	}

	close(jobs)
	wg.Wait()
	log.Println("Exportador detenido")
}

// discoverDynamicNodes consulta la BD y descubre nodos de parametrización
func discoverDynamicNodes(db *sql.DB) map[string]*ParametrizationNode {
	nodes := make(map[string]*ParametrizationNode)

	// Obtener todas las fábricas
	factories, err := getFactories(db)
	if err != nil {
		log.Printf("⚠️  Error obteniendo fábricas: %v", err)
		return nodes
	}

	// Para cada fábrica y tabla de parametrización
	for _, factory := range factories {
		for _, table := range parametrizationTables {
			discovered := discoverParametrizationNodesForTable(db, factory["code"].(string), factory["id"].(int), table)
			for k, v := range discovered {
				nodes[k] = v
			}
		}
	}

	return nodes
}

// getFactories obtiene todas las fábricas de la BD
func getFactories(db *sql.DB) ([]map[string]interface{}, error) {
	rows, err := db.Query("SELECT id, code, name FROM factory ORDER BY id")
	if err != nil {
		return nil, err
	}
	defer rows.Close()

	factories := []map[string]interface{}{}
	for rows.Next() {
		var id int
		var code, name string
		if err := rows.Scan(&id, &code, &name); err != nil {
			continue
		}
		factories = append(factories, map[string]interface{}{
			"id":   id,
			"code": code,
			"name": name,
		})
	}

	return factories, nil
}

// discoverParametrizationNodesForTable descubre nodos de una tabla de parametrización
func discoverParametrizationNodesForTable(db *sql.DB, factoryCode string, factoryID int, tableName string) map[string]*ParametrizationNode {
	nodes := make(map[string]*ParametrizationNode)

	partitionedTable := fmt.Sprintf("%s_p%d", tableName, factoryID)

	// laboratory_parametrization usa 'material' en lugar de 'parameter'
	paramColumn := "parameter"
	if tableName == "laboratory_parametrization" {
		paramColumn = "material"
	}

	query := fmt.Sprintf(`
		SELECT DISTINCT %s as param_value, categoria 
		FROM %s
		WHERE %s IS NOT NULL AND categoria IS NOT NULL
	`, paramColumn, partitionedTable, paramColumn)

	rows, err := db.Query(query)
	if err != nil {
		return nodes
	}
	defer rows.Close()

	for rows.Next() {
		var paramValue, categoria string
		if err := rows.Scan(&paramValue, &categoria); err != nil {
			continue
		}

		paramValue = strings.TrimSpace(paramValue)
		categoria = strings.TrimSpace(strings.ToLower(categoria))

		if paramValue == "" || categoria == "" {
			continue
		}

		// Crear nodos _from y _to
		for _, tipo := range []string{"from", "to"} {
			nodeID := fmt.Sprintf("ns=2;s=%s.%s.%s.%s.%s", factoryCode, tableName, paramValue, categoria, tipo)
			alias := fmt.Sprintf("%s_%s_%s_%s_%s", factoryCode, tableName, paramValue, categoria, tipo)

			nodes[nodeID] = &ParametrizationNode{
				NodeID:    nodeID,
				Ingenio:   factoryCode,
				Tabla:     tableName,
				Parameter: paramValue,
				Categoria: categoria,
				Tipo:      tipo,
				Alias:     alias,
			}
		}
	}

	return nodes
}

func readAndSet(ctx context.Context, cfg *config.Config, nodeID string, exp *metrics.Exporter) error {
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
	exp.Set(nodeID, f)
	return nil
}
