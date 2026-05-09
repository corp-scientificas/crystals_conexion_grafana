# Despliegue en Railway — crystals_conexion_grafana

## Contexto

Este proyecto se despliega en Railway en el proyecto **Microservices: Supabase->Grafana** del workspace **Corporativa Soluciones Científicas's Projects**.

El despliegue **no** usa git push ni docker build manual. Se hace directamente con Railway CLI desde este workspace.

## Servicios

- middleware
- opcua-server
- exporter
- prometheus

## Requisitos

- Railway CLI instalada
- Sesión iniciada con la cuenta con acceso al proyecto

## Regla importante

Railway guarda el servicio enlazado como estado local. Si cambias de servicio y luego ejecutas otro deploy sin volver a enlazar, puedes subir código al servicio equivocado.

Por eso, **siempre ejecuta primero** el comando de link del servicio justo antes de cada railway up.

## Login

```powershell
railway login
```

## Vincular el proyecto

Si el workspace no está vinculado todavía:

```powershell
railway link --project "Microservices: Supabase->Grafana"
```

Luego verifica:

```powershell
railway status
```

Debe mostrar:

- Project: Microservices: Supabase->Grafana
- Environment: production

## Deploy por servicio

### 1. middleware

```powershell
cd middleware
railway service link middleware
railway up --detach
railway service status
cd ..
```

### 2. opcua-server

```powershell
cd server-opcua
railway service link opcua-server
railway up --detach
railway service status
cd ..
```

### 3. exporter

```powershell
cd exporter-go
railway service link exporter
railway up --detach
railway service status
cd ..
```

### 4. prometheus

Prometheus en Railway **no** se despliega desde monitoring/prometheus. Para Railway existe un paquete específico en la carpeta raíz prometheus.

```powershell
railway service link prometheus
railway up --service prometheus --detach
railway service status -s prometheus
```

## Verificación final

```powershell
railway service status -s middleware
railway service status -s opcua-server
railway service status -s exporter
railway service status -s prometheus
```

Todos deben quedar en estado SUCCESS.

## Logs útiles

```powershell
railway service logs -s middleware --latest --lines 200
railway service logs -s opcua-server --latest --lines 200
railway service logs -s exporter --latest --lines 200
railway service logs -s prometheus --latest --lines 200
```

## Notas específicas de este repo

- Las tablas de parametrization ya no se exponen por OPC UA ni por Prometheus.
- Los triggers de parametrization fueron eliminados de la base de datos de producción.
- El exporter quedó estático: ya no hace discovery dinámico de parametrization.
- La carpeta monitoring/prometheus sigue siendo útil para Docker Compose local.
- La carpeta prometheus existe para que Railway resuelva correctamente el Dockerfile y la configuración de ese servicio.

## Troubleshooting

| Problema | Solución |
|----------|----------|
| El deploy cae en el servicio equivocado | Ejecutar de nuevo railway service link NOMBRE_SERVICIO justo antes de railway up |
| railway status muestra otro servicio distinto al esperado | Repetir railway service link NOMBRE_SERVICIO |
| Prometheus falla buscando Dockerfile | Desplegar el servicio prometheus desde la raíz del repo, no desde monitoring/prometheus |
| Unauthorized | Ejecutar railway login |
| No linked project found | Ejecutar railway link --project "Microservices: Supabase->Grafana" |