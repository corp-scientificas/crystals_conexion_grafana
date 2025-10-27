package metrics

import (
	"strings"
	"sync"

	"github.com/prometheus/client_golang/prometheus"
)

type TagGauge struct {
	Gauge  prometheus.Gauge
	Labels prometheus.Labels
	NodeID string
	Alias  string
}

type Exporter struct {
	mu        sync.RWMutex
	gauges    map[string]*TagGauge // key = nodeId
	namespace string
	registry  *prometheus.Registry
}

func NewExporter(namespace string, reg *prometheus.Registry) *Exporter {
	return &Exporter{
		gauges:    make(map[string]*TagGauge),
		namespace: namespace,
		registry:  reg,
	}
}

// Ensure crea un gauge individual para cada tag con su propio nombre único
func (e *Exporter) Ensure(nodeID string, alias string, labels prometheus.Labels) *TagGauge {
	e.mu.Lock()
	defer e.mu.Unlock()
	if tg, ok := e.gauges[nodeID]; ok {
		return tg
	}

	// Crear un nombre de métrica único basado en el alias
	// Sanitizar el alias para que sea válido en Prometheus (solo letras, números y _)
	metricName := sanitizeMetricName(alias)

	// Crear el gauge con nombre único
	g := prometheus.NewGauge(prometheus.GaugeOpts{
		Namespace:   e.namespace,
		Name:        metricName,
		Help:        "Valor de " + alias + " desde OPC UA",
		ConstLabels: labels,
	})
	e.registry.MustRegister(g)

	tg := &TagGauge{Gauge: g, Labels: labels, NodeID: nodeID, Alias: alias}
	e.gauges[nodeID] = tg
	return tg
}

func (e *Exporter) Set(nodeID string, value float64) {
	e.mu.RLock()
	tg, ok := e.gauges[nodeID]
	e.mu.RUnlock()
	if !ok {
		return
	}
	tg.Gauge.Set(value)
}

// sanitizeMetricName convierte un alias en un nombre válido para Prometheus
// Reemplaza caracteres no válidos por guiones bajos
func sanitizeMetricName(alias string) string {
	// Convertir a minúsculas y reemplazar caracteres no válidos
	name := strings.ToLower(alias)
	name = strings.Map(func(r rune) rune {
		if (r >= 'a' && r <= 'z') || (r >= '0' && r <= '9') || r == '_' {
			return r
		}
		return '_'
	}, name)

	// Asegurar que no empiece con un número
	if len(name) > 0 && name[0] >= '0' && name[0] <= '9' {
		name = "_" + name
	}

	return name
}
