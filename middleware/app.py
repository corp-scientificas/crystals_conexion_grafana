import os
import psycopg2
import select
import json
import time
from opcua import Client, ua
from datetime import datetime

# ========================================
# CONFIGURACIÓN DESDE VARIABLES DE ENTORNO
# ========================================
# Cargar variables de entorno desde .env si existe
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("⚠️  python-dotenv no instalado. Usando variables de entorno del sistema.")

# Conexión a TimescaleDB
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgres://tsdbadmin:Soporte!2025@v9wsmf1s92.o8k9nsb5pv.tsdb.cloud.timescale.com:32450/tsdb?sslmode=require"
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
    # 
    # Los chunks de TimescaleDB se mapean automáticamente vía get_table_mapping():
    # - _hyper_2_X_chunk  -> numero (hypertable_id=2)
    # - _hyper_12_X_chunk -> analysis_categories (hypertable_id=12)
    # - _hyper_17_X_chunk -> historic_analysis_data (hypertable_id=17)
    # - _hyper_20_X_chunk -> laboratory_data (hypertable_id=20)
    # - _hyper_24_X_chunk -> historic_reports (hypertable_id=24)
    # - _hyper_26_X_chunk -> analysis_results (hypertable_id=26)
}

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

def get_table_mapping(tabla):
    """Obtiene el mapeo de nodos para una tabla, detectando chunks automáticamente"""
    # Si la tabla está en NODE_MAP, usarla directamente
    if tabla in NODE_MAP:
        return NODE_MAP[tabla]
    
    # Si es un chunk desconocido (_hyper_X_Y_chunk), intentar mapear a la tabla principal
    if tabla.startswith("_hyper_") and tabla.endswith("_chunk"):
        # Extraer el hypertable_id (número después de _hyper_)
        parts = tabla.split("_")
        if len(parts) >= 3:
            hypertable_id = parts[2]
            
            # Mapeo de hypertable_id a tabla principal (6 tablas)
            hypertable_mapping = {
                "2": "numero",
                "12": "analysis_categories",
                "17": "historic_analysis_data",
                "20": "laboratory_data",
                "24": "historic_reports",
                "26": "analysis_results"
            }
            
            tabla_principal = hypertable_mapping.get(hypertable_id)
            if tabla_principal and tabla_principal in NODE_MAP:
                print(f"  ℹ️  Chunk '{tabla}' mapeado automáticamente a '{tabla_principal}'")
                return NODE_MAP[tabla_principal]
    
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
    """Procesa un evento de una tabla específica"""
    try:
        tabla = payload.get("tabla")
        valores = payload.get("valores", {})
        
        # Usar mapeo automático de chunks
        table_nodes = get_table_mapping(tabla)
        if not table_nodes:
            print(f"⚠️  Tabla '{tabla}' no configurada en NODE_MAP")
            return 0
        
        updates_successful = 0
        
        print(f"📋 Procesando tabla '{tabla}' con {len(valores)} campos")
        
        for campo, valor in valores.items():
            # SALTAR campos NULL/None - no sobrescribir valores existentes
            if valor is None:
                continue
                
            if campo in table_nodes:
                node_id = table_nodes[campo]
                if update_opcua_node(client, node_id, valor):
                    updates_successful += 1
                    print(f"  ✅ {tabla}.{campo} = {valor} → {node_id}")
                else:
                    print(f"  ❌ {tabla}.{campo} = {valor} → {node_id}")
            else:
                print(f"  ⏭️  Campo '{campo}' no mapeado para tabla '{tabla}'")
        
        return updates_successful
    except Exception as e:
        print(f"❌ Error procesando evento de tabla: {e}")
        return 0

def reconnect_database():
    """Reconecta a la base de datos TimescaleDB"""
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
    print(f"🔔 Re-conectado a TimescaleDB y escuchando '{LISTEN_CHANNEL}'")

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

# Inicialización
print("🚀 MIDDLEWARE MULTI-TABLA LOCAL INICIANDO...")
print(f"🗄️  Base de datos: {DATABASE_URL[:50]}...")
print(f"🔗 OPC UA LOCAL: {OPCUA_ENDPOINT}")
print(f"📻 Canal: {LISTEN_CHANNEL}")
print(f"📊 Configurado para {len(NODE_MAP)} tablas:")
for table, columns in NODE_MAP.items():
    print(f"   - {table}: {len(columns)} columnas")

# Establecer conexión inicial a TimescaleDB
conn = psycopg2.connect(DATABASE_URL)
conn.set_isolation_level(psycopg2.extensions.ISOLATION_LEVEL_AUTOCOMMIT)
cursor = conn.cursor()
cursor.execute(f"LISTEN {LISTEN_CHANNEL};")
print(f"🔔 Escuchando eventos en canal '{LISTEN_CHANNEL}'...")

# Conexión al servidor OPC UA
opcua_client = Client(OPCUA_ENDPOINT, timeout=OPCUA_TIMEOUT)
opcua_client.connect()
print("✅ Conectado al servidor OPC UA LOCAL")
print("🎯 Sistema listo para procesar eventos multi-tabla")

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