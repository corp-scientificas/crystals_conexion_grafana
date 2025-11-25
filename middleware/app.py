import os
import psycopg2
import select
import json
import time
from opcua import Client, ua
from datetime import datetime
from psycopg2.extras import RealDictCursor

# ========================================
# CONFIGURACIÓN DESDE VARIABLES DE ENTORNO
# ========================================
# Cargar variables de entorno desde .env si existe
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("⚠️  python-dotenv no instalado. Usando variables de entorno del sistema.")

# Conexión a Supabase
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgres://postgres.iwmrkcuuhvygchesovwl:Soporte!2025@aws-1-us-east-1.pooler.supabase.com:5432/postgres?sslmode=require"
)

# Configuración de reintentos
RETRY_SECONDS = int(os.getenv("RETRY_SECONDS", "5"))

# Configuración LOCAL para pruebas
OPCUA_ENDPOINT = os.getenv("OPCUA_ENDPOINT", "opc.tcp://localhost:4840")

# Timeout para conexiones OPC UA
OPCUA_TIMEOUT = int(os.getenv("OPCUA_TIMEOUT", "10"))

# Canal de notificaciones
LISTEN_CHANNEL = os.getenv("LISTEN_CHANNEL", "crystals_results")

# Mapeo de tablas y columnas a nodos OPC UA
NODE_MAP = {
    "numero": {
        "valor": "ns=2;s=numero.valor"
    },
    "analysis_categories": {
        "id": "ns=2;s=analysis_categories.id",
        "historic_reports_id": "ns=2;s=analysis_categories.historic_reports_id",
        "batch_number": "ns=2;s=analysis_categories.batch_number",
        "username": "ns=2;s=analysis_categories.username",
        "baking_time": "ns=2;s=analysis_categories.baking_time",
        "mass_number": "ns=2;s=analysis_categories.mass_number",
        "time": "ns=2;s=analysis_categories.time"
    },
    "historic_analysis_data": {
        "id": "ns=2;s=historic_analysis_data.id",
        "historic_reports_id": "ns=2;s=historic_analysis_data.historic_reports_id",
        "range_class": "ns=2;s=historic_analysis_data.range_class",
        "object_length": "ns=2;s=historic_analysis_data.object_length",
        "pct_object_length": "ns=2;s=historic_analysis_data.pct_object_length",
        "mean_object_length": "ns=2;s=historic_analysis_data.mean_object_length",
        "object_width": "ns=2;s=historic_analysis_data.object_width",
        "pct_object_width": "ns=2;s=historic_analysis_data.pct_object_width",
        "mean_object_width": "ns=2;s=historic_analysis_data.mean_object_width",
        "long_crystals": "ns=2;s=historic_analysis_data.long_crystals",
        "time": "ns=2;s=historic_analysis_data.time"
    },
    "historic_reports": {
        "id": "ns=2;s=historic_reports.id",
        "time": "ns=2;s=historic_reports.time",
        "calibration_id": "ns=2;s=historic_reports.calibration_id",
        "calibration": "ns=2;s=historic_reports.calibration",
        "correlation": "ns=2;s=historic_reports.correlation",
        "width_min": "ns=2;s=historic_reports.width_min",
        "width_max": "ns=2;s=historic_reports.width_max",
        "width_sd": "ns=2;s=historic_reports.width_sd",
        "width_cv": "ns=2;s=historic_reports.width_cv",
        "width_mean": "ns=2;s=historic_reports.width_mean",
        "width_sum": "ns=2;s=historic_reports.width_sum",
        "width_range": "ns=2;s=historic_reports.width_range",
        "width_samples": "ns=2;s=historic_reports.width_samples",
        "height_min": "ns=2;s=historic_reports.height_min",
        "height_max": "ns=2;s=historic_reports.height_max",
        "height_sd": "ns=2;s=historic_reports.height_sd",
        "height_cv": "ns=2;s=historic_reports.height_cv",
        "height_mean": "ns=2;s=historic_reports.height_mean",
        "height_sum": "ns=2;s=historic_reports.height_sum",
        "height_range": "ns=2;s=historic_reports.height_range",
        "height_samples": "ns=2;s=historic_reports.height_samples"
    },
    "laboratory_data": {
        "id": "ns=2;s=laboratory_data.id",
        "time": "ns=2;s=laboratory_data.time",
        "pza_licor": "ns=2;s=laboratory_data.pza_licor",
        "pza_sirope": "ns=2;s=laboratory_data.pza_sirope",
        "pza_masa_refino": "ns=2;s=laboratory_data.pza_masa_refino",
        "pza_magma_b": "ns=2;s=laboratory_data.pza_magma_b",
        "pza_meladura": "ns=2;s=laboratory_data.pza_meladura",
        "pza_masa_a": "ns=2;s=laboratory_data.pza_masa_a",
        "pza_lavado_a": "ns=2;s=laboratory_data.pza_lavado_a",
        "pza_nutsch_a": "ns=2;s=laboratory_data.pza_nutsch_a",
        "pza_magma_c": "ns=2;s=laboratory_data.pza_magma_c",
        "pza_miel_a": "ns=2;s=laboratory_data.pza_miel_a",
        "pza_masa_b": "ns=2;s=laboratory_data.pza_masa_b",
        "pza_nutsch_b": "ns=2;s=laboratory_data.pza_nutsch_b",
        "pza_cr_des": "ns=2;s=laboratory_data.pza_cr_des",
        "pza_miel_b": "ns=2;s=laboratory_data.pza_miel_b",
        "pza_masa_c": "ns=2;s=laboratory_data.pza_masa_c",
        "pza_nutsch_c": "ns=2;s=laboratory_data.pza_nutsch_c",
        "pza_miel_final": "ns=2;s=laboratory_data.pza_miel_final",
        "bx_masa_c": "ns=2;s=laboratory_data.bx_masa_c",
        "bx_cristal_des": "ns=2;s=laboratory_data.bx_cristal_des",
        "bx_nutsch_c": "ns=2;s=laboratory_data.bx_nutsch_c",
        "bx_masa_b": "ns=2;s=laboratory_data.bx_masa_b",
        "bx_masa_a": "ns=2;s=laboratory_data.bx_masa_a",
        "bx_magma_b": "ns=2;s=laboratory_data.bx_magma_b",
        "bx_masa_refino": "ns=2;s=laboratory_data.bx_masa_refino",
        "bx_magma_c": "ns=2;s=laboratory_data.bx_magma_c",
        "bx_miel_final": "ns=2;s=laboratory_data.bx_miel_final",
        "bx_nutsch_b": "ns=2;s=laboratory_data.bx_nutsch_b",
        "bx_miel_b": "ns=2;s=laboratory_data.bx_miel_b",
        "bx_miel_a": "ns=2;s=laboratory_data.bx_miel_a",
        "bx_lavado_a": "ns=2;s=laboratory_data.bx_lavado_a",
        "bx_nutsch_a": "ns=2;s=laboratory_data.bx_nutsch_a",
        "bx_sirope": "ns=2;s=laboratory_data.bx_sirope",
        "bx_del_licor": "ns=2;s=laboratory_data.bx_del_licor",
        "bx_meladura": "ns=2;s=laboratory_data.bx_meladura",
        "pol_azuc": "ns=2;s=laboratory_data.pol_azuc",
        "sol_tota_hda_azu": "ns=2;s=laboratory_data.sol_tota_hda_azu"
    },
    "analysis_results": {
        "id": "ns=2;s=analysis_results.id",
        "time": "ns=2;s=analysis_results.time",
        "mean": "ns=2;s=analysis_results.mean",
        "cv": "ns=2;s=analysis_results.cv",
        "pct_fine": "ns=2;s=analysis_results.pct_fine",
        "pct_small": "ns=2;s=analysis_results.pct_small",
        "pct_optimal": "ns=2;s=analysis_results.pct_optimal",
        "pct_large": "ns=2;s=analysis_results.pct_large",
        "pct_very_large": "ns=2;s=analysis_results.pct_very_large",
        "ratio_l_to_w": "ns=2;s=analysis_results.ratio_l_to_w",
        "elongated_crystals": "ns=2;s=analysis_results.elongated_crystals",
        "pct_powder": "ns=2;s=analysis_results.pct_powder",
        "historic_report_id": "ns=2;s=analysis_results.historic_report_id"
    }
    # Nota: analysis_data eliminada - no se usa en producción
    # Solo se mantienen las 6 tablas principales: numero, analysis_categories,
    # historic_analysis_data, historic_reports, laboratory_data, analysis_results
}

# ========================================
# VARIABLES GLOBALES MULTI-FÁBRICA
# ========================================
ALL_FACTORIES = []
FACTORY_NODE_MAPS = {}  # {factory_code: {tabla: {campo: node_id}}}

def get_all_factories():
    """Obtiene todas las fábricas de la base de datos"""
    temp_conn = psycopg2.connect(DATABASE_URL)
    cursor = temp_conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute("SELECT id, code, name FROM factory ORDER BY id;")
    factories = cursor.fetchall()
    cursor.close()
    temp_conn.close()
    return [dict(factory) for factory in factories]

def create_node_map_for_factory(factory_code):
    """Crea un NODE_MAP con prefijo de código de fábrica
    Ejemplo: ns=2;s=ALTA.laboratory_data.bx_masa_c
    """
    factory_node_map = {}
    
    for table_name, columns in NODE_MAP.items():
        factory_node_map[table_name] = {}
        for column_name, node_id in columns.items():
            # Cambiar: ns=2;s=table.column → ns=2;s=CODE.table.column
            new_node_id = node_id.replace("ns=2;s=", f"ns=2;s={factory_code}.")
            factory_node_map[table_name][column_name] = new_node_id
    
    return factory_node_map

def build_factory_node_maps():
    """Construye NODE_MAPs para todas las fábricas"""
    global ALL_FACTORIES, FACTORY_NODE_MAPS
    
    ALL_FACTORIES = get_all_factories()
    
    print(f"\n🏭 Construyendo NODE_MAPs para {len(ALL_FACTORIES)} fábrica(s)...")
    
    for factory in ALL_FACTORIES:
        factory_code = factory['code']
        FACTORY_NODE_MAPS[factory_code] = create_node_map_for_factory(factory_code)
        
        # Contar nodos
        node_count = sum(len(columns) for columns in FACTORY_NODE_MAPS[factory_code].values())
        print(f"   ✅ {factory_code} (ID={factory['id']}, {factory['name']}): {node_count} nodos")
    
    total_nodes = len(ALL_FACTORIES) * 92
    print(f"\n📊 Total de nodos OPC UA a monitorear: {total_nodes} ({len(ALL_FACTORIES)} fábricas × 92 campos)")

def get_partition_table_name(base_table_name, factory_id):
    """Genera el nombre de la tabla particionada basado en factory_id"""
    return f"{base_table_name}_p{factory_id}"

def safe_convert_value(value):
    """Convierte valores de forma segura para OPC UA con preservación de tipos"""
    # Valores nulos
    if value is None:
        return ""
    
    # Tipos primitivos soportados directamente
    if isinstance(value, bool):
        return value
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        # Validar que no sea NaN o Inf
        if str(value).lower() in ['nan', 'inf', '-inf']:
            return 0.0
        return value
    if isinstance(value, str):
        return value
    
    # Timestamps y fechas - convertir a ISO 8601
    if hasattr(value, 'isoformat'):
        return value.isoformat()
    
    # Decimals de PostgreSQL
    try:
        from decimal import Decimal
        if isinstance(value, Decimal):
            return float(value)
    except ImportError:
        pass
    
    # UUID
    if hasattr(value, 'hex'):
        return str(value)
    
    # Para otros tipos complejos, convertir a string como último recurso
    return str(value)

def get_table_mapping(tabla, factory_code):
    """Obtiene el mapeo de nodos para una tabla y fábrica específica"""
    if factory_code in FACTORY_NODE_MAPS:
        factory_node_map = FACTORY_NODE_MAPS[factory_code]
        if tabla in factory_node_map:
            return factory_node_map[tabla]
    return None

def update_opcua_node(client, node_id, value):
    """Actualiza un nodo OPC UA con manejo de errores"""
    try:
        node = client.get_node(node_id)
        converted_value = safe_convert_value(value)
        node.set_value(converted_value)
        return True
    except Exception as e:
        print(f"⚠️  Error actualizando nodo {node_id}: {e}")
        return False

def process_table_event(client, payload):
    """Procesa un evento de una tabla específica, manejando particiones multi-fábrica"""
    try:
        tabla = payload.get("tabla")
        valores = payload.get("valores", {})
        
        # Extraer nombre base y factory_id de la partición
        # Ejemplo: laboratory_data_p1 → base=laboratory_data, factory_id=1
        base_table_name = tabla
        factory_id = None
        
        if "_p" in tabla and tabla.split("_p")[-1].isdigit():
            parts = tabla.rsplit("_p", 1)
            base_table_name = parts[0]
            factory_id = int(parts[1])
            print(f"📦 Tabla particionada: {tabla} (base: {base_table_name}, factory_id: {factory_id})")
        
        # Buscar el código de fábrica
        factory_code = None
        for factory in ALL_FACTORIES:
            if factory['id'] == factory_id:
                factory_code = factory['code']
                break
        
        if not factory_code:
            print(f"⚠️  Factory ID {factory_id} no encontrado")
            return 0
        
        # Obtener mapeo de nodos para esta fábrica
        table_nodes = get_table_mapping(base_table_name, factory_code)
        if not table_nodes:
            print(f"⚠️  Tabla '{base_table_name}' no configurada para factory '{factory_code}'")
            return 0
        
        updates_successful = 0
        
        print(f"📋 Procesando '{tabla}' (Factory: {factory_code}) - {len(valores)} campos")
        
        for campo, valor in valores.items():
            # SALTAR campos NULL/None
            if valor is None:
                continue
                
            if campo in table_nodes:
                node_id = table_nodes[campo]
                if update_opcua_node(client, node_id, valor):
                    updates_successful += 1
                    print(f"  ✅ {factory_code}.{base_table_name}.{campo} = {valor}")
                else:
                    print(f"  ❌ Error actualizando {factory_code}.{base_table_name}.{campo}")
            else:
                print(f"  ⏭️  Campo '{campo}' no mapeado")
        
        return updates_successful
    except Exception as e:
        print(f"❌ Error procesando evento: {e}")
        return 0

def reconnect_database():
    """Reconecta a la base de datos PostgreSQL/Supabase"""
    global conn, cursor
    try:
        if cursor:
            cursor.close()
    except:
        pass
    try:
        if conn:
            conn.close()
    except:
        pass
    
    time.sleep(RETRY_SECONDS)
    conn = psycopg2.connect(DATABASE_URL)
    conn.set_isolation_level(psycopg2.extensions.ISOLATION_LEVEL_AUTOCOMMIT)
    cursor = conn.cursor()
    cursor.execute(f"LISTEN {LISTEN_CHANNEL};")
    print(f"🔔 Re-conectado a PostgreSQL/Supabase y escuchando '{LISTEN_CHANNEL}'")

def reconnect_opcua():
    """Reconecta al servidor OPC UA"""
    global opcua_client
    try:
        opcua_client.disconnect()
    except:
        pass
    
    time.sleep(RETRY_SECONDS)
    opcua_client = Client(OPCUA_ENDPOINT, timeout=OPCUA_TIMEOUT)
    opcua_client.connect()
    print(f"🔗 Re-conectado a OPC UA en {OPCUA_ENDPOINT}")

def load_initial_data_from_partition(client, table_name, factory_id, factory_code):
    """Carga los datos iniciales de una partición específica y actualiza los nodos OPC UA"""
    try:
        partition_table = get_partition_table_name(table_name, factory_id)
        
        temp_conn = psycopg2.connect(DATABASE_URL)
        cursor = temp_conn.cursor(cursor_factory=RealDictCursor)
        
        # Obtener el último registro de la partición
        query = f"SELECT * FROM {partition_table} ORDER BY id DESC LIMIT 1;"
        cursor.execute(query)
        result = cursor.fetchone()
        
        cursor.close()
        temp_conn.close()
        
        if result:
            data = dict(result)
            table_nodes = get_table_mapping(table_name, factory_code)
            
            if table_nodes:
                updates = 0
                print(f"  📥 Cargando {partition_table} (Factory: {factory_code})...")
                
                for campo, valor in data.items():
                    if valor is not None and campo in table_nodes:
                        node_id = table_nodes[campo]
                        if update_opcua_node(client, node_id, valor):
                            updates += 1
                
                print(f"  ✅ {updates} campos actualizados desde {partition_table}")
                return updates
        else:
            print(f"  ⚠️  No hay datos en {partition_table}")
            return 0
            
    except Exception as e:
        print(f"  ❌ Error cargando {table_name} (Factory: {factory_code}): {e}")
        return 0

# ========================================
# INICIALIZACIÓN SISTEMA MULTI-FÁBRICA
# ========================================
print("🚀 MIDDLEWARE MULTI-FÁBRICA INICIANDO...")
print(f"🗄️  Base de datos: {DATABASE_URL[:50]}...")
print(f"🔗 OPC UA: {OPCUA_ENDPOINT}")
print(f"📻 Canal: {LISTEN_CHANNEL}")

# Construir NODE_MAPs para todas las fábricas
build_factory_node_maps()

print(f"\n📊 Tablas configuradas: {len(NODE_MAP)}")
for table_name in NODE_MAP.keys():
    print(f"   - {table_name}")

# Establecer conexión a PostgreSQL/Supabase
conn = psycopg2.connect(DATABASE_URL)
conn.set_isolation_level(psycopg2.extensions.ISOLATION_LEVEL_AUTOCOMMIT)
cursor = conn.cursor()
cursor.execute(f"LISTEN {LISTEN_CHANNEL};")
print(f"\n🔔 Escuchando eventos en canal '{LISTEN_CHANNEL}'...")

# Conexión al servidor OPC UA
opcua_client = Client(OPCUA_ENDPOINT, timeout=OPCUA_TIMEOUT)
opcua_client.connect()
print("✅ Conectado al servidor OPC UA")

# Cargar datos iniciales de TODAS las particiones
print(f"\n🔄 Cargando datos iniciales de todas las particiones...")
total_initial_updates = 0

for factory in ALL_FACTORIES:
    factory_id = factory['id']
    factory_code = factory['code']
    factory_name = factory['name']
    
    print(f"\n  🏭 Fábrica: {factory_code} (ID={factory_id}, {factory_name})")
    
    for table_name in NODE_MAP.keys():
        if table_name != "numero":  # Saltar tabla de prueba
            updates = load_initial_data_from_partition(opcua_client, table_name, factory_id, factory_code)
            total_initial_updates += updates

print(f"\n✅ Carga inicial completada: {total_initial_updates} nodos actualizados")
print(f"🎯 Sistema listo para procesar eventos de {len(ALL_FACTORIES)} fábrica(s)")


# Loop principal
try:
    events_processed = 0
    while True:
        # Esperar eventos del canal
        try:
            ready = select.select([conn], [], [], 5)
        except Exception as e:
            print(f"[{datetime.now()}] ⚠️ Error en select() de DB: {e}. Re-conectando...")
            reconnect_database()
            continue

        if ready == ([], [], []):
            continue

        try:
            conn.poll()
        except Exception as e:
            print(f"[{datetime.now()}] ⚠️ Error en poll() de DB: {e}. Re-conectando...")
            reconnect_database()
            continue
            
        # Procesar notificaciones
        while conn.notifies:
            notify = conn.notifies.pop(0)
            try:
                payload = json.loads(notify.payload)
                events_processed += 1
                
                print(f"\n📨 [{datetime.now()}] Evento #{events_processed} recibido:")
                print(f"   Canal: {notify.channel}")
                print(f"   Payload: {json.dumps(payload, indent=2, ensure_ascii=False)}")
                
                # Procesar el evento
                updates = process_table_event(opcua_client, payload)
                print(f"   ✅ {updates} nodos OPC UA actualizados")
                
            except json.JSONDecodeError as e:
                print(f"❌ Error decodificando JSON: {e}")
                print(f"   Payload raw: {notify.payload}")
            except Exception as e:
                print(f"❌ Error procesando evento: {e}")
                # Intentar reconectar OPC UA si hay error
                try:
                    reconnect_opcua()
                except Exception as e2:
                    print(f"❌ Error reconectando OPC UA: {e2}")

except KeyboardInterrupt:
    print(f"\n🛑 Cerrando middleware... ({events_processed} eventos procesados)")
    try:
        opcua_client.disconnect()
    except:
        pass
    try:
        cursor.close()
        conn.close()
    except:
        pass
    print("✅ Conexiones cerradas correctamente")
except Exception as e:
    print(f"❌ Error fatal: {e}")
finally:
    print("👋 Middleware terminado")