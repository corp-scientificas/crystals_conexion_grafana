# OPC UA Prometheus Exporter (crystals_*)

Primera versión del exporter que:
- Lee configuración YAML (tags y metadatos)
- Hace lecturas periódicas de NodeIds OPC UA
- Expone métricas Gauge en `/metrics`
- Métricas internas: `exporter_scrapes_total`, `exporter_latency_seconds`, `exporter_errors_total`

## Compilar y ejecutar
```bash
cd exporter-go
go build ./cmd/exporter
./exporter -config config.example.yaml -listen :9100
```

Luego visitar: http://localhost:9100/metrics

## Formato de métrica principal
`crystals_value{ingenio="demo",proceso="general",alias="numero_valor",unidad="unidad"} 5.0`

## Próximas mejoras sugeridas
- Sesión OPC UA persistente y lecturas batch (ReadRequest con múltiples NodeIds)
- Retries y circuito abierto
- Cache/config desde API externa con TTL
- Métricas por estado de conexión
- Tests de integración automatizados
