#!/bin/bash

# Script de inicio rápido para el sistema de monitoreo de cristales
# Uso: ./start.sh [build|logs|stop|restart|status]

set -e

# Colores para output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Función para mostrar banner
show_banner() {
    echo -e "${BLUE}"
    cat << "EOF"
╔═══════════════════════════════════════════════════════════╗
║   Sistema de Monitoreo de Cristales - Docker Compose     ║
║                                                           ║
║   🔧 OPC UA Server    📊 Prometheus    📈 Grafana        ║
║   🔄 Middleware       📉 Exporter                         ║
╚═══════════════════════════════════════════════════════════╝
EOF
    echo -e "${NC}"
}

# Función para verificar Docker
check_docker() {
    if ! command -v docker &> /dev/null; then
        echo -e "${RED}❌ Docker no está instalado${NC}"
        exit 1
    fi
    
    if ! command -v docker-compose &> /dev/null; then
        echo -e "${RED}❌ Docker Compose no está instalado${NC}"
        exit 1
    fi
    
    if ! docker info &> /dev/null; then
        echo -e "${RED}❌ Docker no está corriendo${NC}"
        exit 1
    fi
    
    echo -e "${GREEN}✅ Docker está listo${NC}"
}

# Función para verificar .env
check_env() {
    if [ ! -f .env ]; then
        echo -e "${YELLOW}⚠️  Archivo .env no encontrado${NC}"
        echo -e "${BLUE}📝 Copiando .env.example a .env...${NC}"
        cp .env.example .env
        echo -e "${GREEN}✅ Archivo .env creado${NC}"
        echo -e "${YELLOW}⚠️  Por favor revisa y actualiza las credenciales en .env${NC}"
        read -p "Presiona Enter para continuar..."
    fi
}

# Función para build
do_build() {
    echo -e "${BLUE}🔨 Construyendo imágenes...${NC}"
    docker-compose build --no-cache
    echo -e "${GREEN}✅ Imágenes construidas exitosamente${NC}"
}

# Función para start
do_start() {
    echo -e "${BLUE}🚀 Iniciando servicios...${NC}"
    docker-compose up -d
    
    echo ""
    echo -e "${GREEN}✅ Servicios iniciados${NC}"
    echo ""
    echo -e "${BLUE}📊 Estado de los servicios:${NC}"
    docker-compose ps
    
    echo ""
    echo -e "${BLUE}🌐 URLs de acceso:${NC}"
    echo -e "  ${GREEN}• OPC UA Server:${NC}    opc.tcp://localhost:4840"
    echo -e "  ${GREEN}• Exporter Metrics:${NC}  http://localhost:9100/metrics"
    echo -e "  ${GREEN}• Prometheus:${NC}        http://localhost:9090"
    echo -e "  ${GREEN}• Grafana:${NC}           http://localhost:3000"
    echo ""
    echo -e "${YELLOW}💡 Ver logs: ./start.sh logs${NC}"
    echo -e "${YELLOW}💡 Ver logs de un servicio: docker-compose logs -f [servicio]${NC}"
}

# Función para logs
do_logs() {
    if [ -n "$2" ]; then
        echo -e "${BLUE}📜 Mostrando logs de: $2${NC}"
        docker-compose logs -f "$2"
    else
        echo -e "${BLUE}📜 Mostrando logs de todos los servicios...${NC}"
        docker-compose logs -f
    fi
}

# Función para stop
do_stop() {
    echo -e "${YELLOW}🛑 Deteniendo servicios...${NC}"
    docker-compose down
    echo -e "${GREEN}✅ Servicios detenidos${NC}"
}

# Función para restart
do_restart() {
    if [ -n "$2" ]; then
        echo -e "${BLUE}🔄 Reiniciando servicio: $2${NC}"
        docker-compose restart "$2"
        echo -e "${GREEN}✅ Servicio $2 reiniciado${NC}"
    else
        echo -e "${BLUE}🔄 Reiniciando todos los servicios...${NC}"
        docker-compose restart
        echo -e "${GREEN}✅ Todos los servicios reiniciados${NC}"
    fi
}

# Función para status
do_status() {
    echo -e "${BLUE}📊 Estado de los servicios:${NC}"
    docker-compose ps
    echo ""
    
    # Verificar healthchecks
    echo -e "${BLUE}🏥 Estado de salud:${NC}"
    
    # OPC UA Server
    if docker-compose ps opcua-server | grep -q "healthy"; then
        echo -e "  ${GREEN}✅ OPC UA Server: Healthy${NC}"
    elif docker-compose ps opcua-server | grep -q "Up"; then
        echo -e "  ${YELLOW}⚠️  OPC UA Server: Starting...${NC}"
    else
        echo -e "  ${RED}❌ OPC UA Server: Down${NC}"
    fi
    
    # Otros servicios
    for service in middleware exporter prometheus grafana; do
        if docker-compose ps $service | grep -q "Up"; then
            echo -e "  ${GREEN}✅ $(echo $service | awk '{print toupper(substr($0,1,1)) tolower(substr($0,2))}'):${NC} Running"
        else
            echo -e "  ${RED}❌ $(echo $service | awk '{print toupper(substr($0,1,1)) tolower(substr($0,2))}'):${NC} Down"
        fi
    done
}

# Función para cleanup
do_cleanup() {
    echo -e "${RED}🗑️  ¿Estás seguro de que quieres eliminar TODO (contenedores, volúmenes, redes)?${NC}"
    read -p "Escribe 'yes' para continuar: " confirm
    
    if [ "$confirm" = "yes" ]; then
        echo -e "${YELLOW}🗑️  Limpiando todo...${NC}"
        docker-compose down -v --rmi local
        echo -e "${GREEN}✅ Limpieza completada${NC}"
    else
        echo -e "${BLUE}❌ Limpieza cancelada${NC}"
    fi
}

# Función para help
show_help() {
    cat << EOF
${GREEN}Uso:${NC} ./start.sh [comando]

${BLUE}Comandos disponibles:${NC}
  ${GREEN}start${NC}           Iniciar todos los servicios
  ${GREEN}stop${NC}            Detener todos los servicios
  ${GREEN}restart${NC} [srv]   Reiniciar todos o un servicio específico
  ${GREEN}build${NC}           Reconstruir las imágenes
  ${GREEN}logs${NC} [srv]      Ver logs (todos o de un servicio)
  ${GREEN}status${NC}          Ver estado de los servicios
  ${GREEN}cleanup${NC}         Eliminar todo (contenedores, volúmenes, imágenes)
  ${GREEN}help${NC}            Mostrar esta ayuda

${BLUE}Ejemplos:${NC}
  ./start.sh start              # Iniciar todos los servicios
  ./start.sh logs middleware    # Ver logs del middleware
  ./start.sh restart exporter   # Reiniciar solo el exporter
  ./start.sh build              # Reconstruir imágenes
  
${BLUE}Servicios disponibles:${NC}
  - opcua-server   (Puerto 4840)
  - middleware
  - exporter       (Puerto 9100)
  - prometheus     (Puerto 9090)
  - grafana        (Puerto 3000)
EOF
}

# Main
show_banner
check_docker
check_env

case "${1:-start}" in
    start)
        do_start
        ;;
    stop)
        do_stop
        ;;
    restart)
        do_restart "$@"
        ;;
    build)
        do_build
        ;;
    logs)
        do_logs "$@"
        ;;
    status)
        do_status
        ;;
    cleanup)
        do_cleanup
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        echo -e "${RED}❌ Comando desconocido: $1${NC}"
        echo ""
        show_help
        exit 1
        ;;
esac
