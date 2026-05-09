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

type TagGaugeVec struct {
	GaugeVec *prometheus.GaugeVec
	Labels   prometheus.Labels
	NodeID   string
	Alias    string
}

type Exporter struct {
	mu        sync.RWMutex
	gauges    map[string]*TagGauge    // key = nodeId (para métricas normales)
	gaugeVecs map[string]*TagGaugeVec // key = nodeId (para analysis_results con calibration_id)
	namespace string
	registry  *prometheus.Registry
}

func NewExporter(namespace string, reg *prometheus.Registry) *Exporter {
	return &Exporter{
		gauges:    make(map[string]*TagGauge),
		gaugeVecs: make(map[string]*TagGaugeVec),
		namespace: namespace,
		registry:  reg,
	}
}

// Ensure crea un gauge individual para cada tag con su propio nombre único
// Para métricas de analysis_results (excepto calibration_id), crea GaugeVec con label dinámico
func (e *Exporter) Ensure(nodeID string, alias string, labels prometheus.Labels) interface{} {
	e.mu.Lock()
	defer e.mu.Unlock()
	
	// Verificar si ya existe
	if tg, ok := e.gauges[nodeID]; ok {
		return tg
	}
	if tgv, ok := e.gaugeVecs[nodeID]; ok {
		return tgv
	}

	// Sanitizar nombre de métrica
	metricName := sanitizeMetricName(alias)
	
	// Determinar si es una métrica de analysis_results (excepto calibration_id)
	// SOLO analysis_results usa labels dinámicos
	isAnalysisResults := strings.Contains(alias, "_analysis_results_") && 
	                     !strings.Contains(alias, "_calibration_id") && 
	                     !strings.Contains(alias, "_calibration_name")
	
	if isAnalysisResults {
		// Crear GaugeVec con label dinámico calibration_id
		gv := prometheus.NewGaugeVec(
			prometheus.GaugeOpts{
				Namespace:   e.namespace,
				Name:        metricName,
				Help:        "Valor de " + alias + " desde OPC UA (con calibration_id)",
				ConstLabels: labels,
			},
			[]string{"calibration_id"}, // Label variable
		)
		e.registry.MustRegister(gv)
		
		tgv := &TagGaugeVec{GaugeVec: gv, Labels: labels, NodeID: nodeID, Alias: alias}
		e.gaugeVecs[nodeID] = tgv
		return tgv
	}
	
	// Gauge normal para las demás métricas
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

// SetWithLabel escribe un valor con label dinámico (para analysis_results)
func (e *Exporter) SetWithLabel(nodeID string, value float64, calibrationID string) {
	e.mu.RLock()
	tgv, ok := e.gaugeVecs[nodeID]
	e.mu.RUnlock()
	if !ok {
		return
	}
	tgv.GaugeVec.WithLabelValues(calibrationID).Set(value)
}

// ResetCalibrationMetrics elimina las series de un calibration_id específico para un ingenio
func (e *Exporter) ResetCalibrationMetrics(ingenio string, oldCalibrationID string) {
	e.mu.RLock()
	defer e.mu.RUnlock()
	
	// Eliminar las series con el oldCalibrationID de todos los GaugeVecs
	for _, tgv := range e.gaugeVecs {
		// Verificar si este GaugeVec pertenece al ingenio correcto
		if tgv.Labels["ingenio"] == ingenio {
			// Eliminar la serie con el label calibration_id anterior
			tgv.GaugeVec.DeleteLabelValues(oldCalibrationID)
		}
	}
}

// IsGaugeVec verifica si un nodeID corresponde a un GaugeVec
func (e *Exporter) IsGaugeVec(nodeID string) bool {
	e.mu.RLock()
	defer e.mu.RUnlock()
	_, ok := e.gaugeVecs[nodeID]
	return ok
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
