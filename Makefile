.PHONY: help build start stop restart logs status clean test

# Colores
GREEN  := \033[0;32m
YELLOW := \033[1;33m
BLUE   := \033[0;34m
NC     := \033[0m # No Color

help: ## Mostrar ayuda
	@echo "$(BLUE)Sistema de Monitoreo de Cristales - Docker Compose$(NC)"
	@echo ""
	@echo "$(GREEN)Comandos disponibles:$(NC)"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  $(YELLOW)%-15s$(NC) %s\n", $$1, $$2}'

build: ## Construir todas las imágenes
	@echo "$(BLUE)🔨 Construyendo imágenes...$(NC)"
	docker-compose build

start: ## Iniciar todos los servicios
	@echo "$(BLUE)🚀 Iniciando servicios...$(NC)"
	docker-compose up -d
	@echo ""
	@echo "$(GREEN)✅ Servicios iniciados$(NC)"
	@echo "$(BLUE)🌐 URLs de acceso:$(NC)"
	@echo "  • OPC UA Server:    opc.tcp://localhost:4840"
	@echo "  • Exporter Metrics: http://localhost:9100/metrics"
	@echo "  • Prometheus:       http://localhost:9090"
	@echo "  • Grafana:          http://localhost:3000"

stop: ## Detener todos los servicios
	@echo "$(YELLOW)🛑 Deteniendo servicios...$(NC)"
	docker-compose down

restart: ## Reiniciar todos los servicios
	@echo "$(BLUE)🔄 Reiniciando servicios...$(NC)"
	docker-compose restart

logs: ## Ver logs de todos los servicios
	docker-compose logs -f

logs-opcua: ## Ver logs del OPC UA Server
	docker-compose logs -f opcua-server

logs-middleware: ## Ver logs del Middleware
	docker-compose logs -f middleware

logs-exporter: ## Ver logs del Exporter
	docker-compose logs -f exporter

logs-prometheus: ## Ver logs de Prometheus
	docker-compose logs -f prometheus

logs-grafana: ## Ver logs de Grafana
	docker-compose logs -f grafana

status: ## Ver estado de los servicios
	@echo "$(BLUE)📊 Estado de los servicios:$(NC)"
	@docker-compose ps

clean: ## Limpiar contenedores, redes y volúmenes
	@echo "$(RED)⚠️  Eliminando contenedores, redes y volúmenes...$(NC)"
	docker-compose down -v

clean-all: ## Limpiar TODO (incluye imágenes)
	@echo "$(RED)⚠️  Eliminando TODO (contenedores, redes, volúmenes e imágenes)...$(NC)"
	docker-compose down -v --rmi all

test: ## Probar conexión a los servicios
	@echo "$(BLUE)🧪 Probando servicios...$(NC)"
	@echo -n "OPC UA Server:    "
	@nc -z localhost 4840 && echo "$(GREEN)✅ OK$(NC)" || echo "$(RED)❌ FAIL$(NC)"
	@echo -n "Exporter:         "
	@curl -s -o /dev/null -w "%{http_code}" http://localhost:9100/metrics | grep -q 200 && echo "$(GREEN)✅ OK$(NC)" || echo "$(RED)❌ FAIL$(NC)"
	@echo -n "Prometheus:       "
	@curl -s -o /dev/null -w "%{http_code}" http://localhost:9090 | grep -q 200 && echo "$(GREEN)✅ OK$(NC)" || echo "$(RED)❌ FAIL$(NC)"
	@echo -n "Grafana:          "
	@curl -s -o /dev/null -w "%{http_code}" http://localhost:3000 | grep -q 200 && echo "$(GREEN)✅ OK$(NC)" || echo "$(RED)❌ FAIL$(NC)"

rebuild: ## Reconstruir e iniciar todo
	@echo "$(BLUE)🔨 Reconstruyendo todo...$(NC)"
	docker-compose build --no-cache
	@echo "$(BLUE)🚀 Iniciando servicios...$(NC)"
	docker-compose up -d

dev: ## Modo desarrollo (ver logs en tiempo real)
	docker-compose up

shell-opcua: ## Abrir shell en OPC UA Server
	docker-compose exec opcua-server sh

shell-middleware: ## Abrir shell en Middleware
	docker-compose exec middleware sh

shell-exporter: ## Abrir shell en Exporter
	docker-compose exec exporter sh
