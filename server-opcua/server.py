from opcua import Server, ua
from datetime import datetime
import time
import os
import psycopg2
from psycopg2.extras import RealDictCursor

# ========================================
# CONFIGURACIÓN BASE DE DATOS
# ========================================
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgres://postgres.iwmrkcuuhvygchesovwl:Soporte!2025@aws-1-us-east-1.pooler.supabase.com:5432/postgres?sslmode=require"
)

def get_all_factories():
    """Obtiene todas las fábricas de la base de datos"""
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute("SELECT id, code, name FROM factory ORDER BY id;")
    factories = cursor.fetchall()
    cursor.close()
    conn.close()
    return [dict(factory) for factory in factories]

def get_parametrization_nodes_for_factory(table_name, factory_id):
    """
    Consulta la base de datos para obtener combinaciones de parameter + categoria
    y genera nodos dinámicos: tabla.parameter.categoria.from/to
    
    Nota: laboratory_parametrization usa 'material' en lugar de 'parameter'
    """
    try:
        partitioned_table = f"{table_name}_p{factory_id}"
        
        conn = psycopg2.connect(DATABASE_URL)
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # laboratory_parametrization usa 'material' en lugar de 'parameter'
        if table_name == "laboratory_parametrization":
            param_column = "material"
        else:
            param_column = "parameter"
        
        query = f"""
            SELECT DISTINCT {param_column} as param_value, categoria 
            FROM {partitioned_table}
            WHERE {param_column} IS NOT NULL AND categoria IS NOT NULL
            ORDER BY {param_column}, categoria
        """
        cursor.execute(query)
        combinations = cursor.fetchall()
        cursor.close()
        conn.close()
        
        # Generar nodos dinámicos
        dynamic_nodes = {}
        
        for row in combinations:
            param_value = row['param_value'].strip() if row['param_value'] else ''
            categoria = row['categoria'].strip().lower() if row['categoria'] else ''
            
            if not param_value or not categoria:
                continue
            
            # Crear nodos: parameter.categoria.from/to
            node_from = f"{param_value}.{categoria}.from"
            node_to = f"{param_value}.{categoria}.to"
            
            dynamic_nodes[node_from] = {"type": ua.VariantType.Double, "initial": 0.0}
            dynamic_nodes[node_to] = {"type": ua.VariantType.Double, "initial": 0.0}
        
        return dynamic_nodes
        
    except Exception as e:
        print(f"⚠️  Error obteniendo nodos de parametrización para {table_name}_p{factory_id}: {e}")
        return {}

# ========================================
# ESTRUCTURA BASE DE NODOS (6 TABLAS REGULARES)
# ========================================
NODE_STRUCTURE = {
    "numero": {
        "valor": {"type": ua.VariantType.Double, "initial": 0.0}
    },
    "analysis_categories": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "historic_reports_id": {"type": ua.VariantType.Int64, "initial": 0},
        "batch_number": {"type": ua.VariantType.String, "initial": ""},
        "username": {"type": ua.VariantType.String, "initial": ""},
        "baking_time": {"type": ua.VariantType.Double, "initial": 0.0},
        "mass_number": {"type": ua.VariantType.Int64, "initial": 0},
        "time": {"type": ua.VariantType.String, "initial": ""}
    },
    "historic_analysis_data": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "historic_reports_id": {"type": ua.VariantType.Int64, "initial": 0},
        "range_class": {"type": ua.VariantType.String, "initial": ""},
        "object_length": {"type": ua.VariantType.Double, "initial": 0.0},
        "pct_object_length": {"type": ua.VariantType.Double, "initial": 0.0},
        "mean_object_length": {"type": ua.VariantType.Double, "initial": 0.0},
        "object_width": {"type": ua.VariantType.Double, "initial": 0.0},
        "pct_object_width": {"type": ua.VariantType.Double, "initial": 0.0},
        "mean_object_width": {"type": ua.VariantType.Double, "initial": 0.0},
        "long_crystals": {"type": ua.VariantType.Int64, "initial": 0},
        "time": {"type": ua.VariantType.String, "initial": ""}
    },
    "historic_reports": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "time": {"type": ua.VariantType.String, "initial": ""},
        "calibration_id": {"type": ua.VariantType.Int64, "initial": 0},
        "calibration": {"type": ua.VariantType.Double, "initial": 0.0},
        "correlation": {"type": ua.VariantType.Double, "initial": 0.0},
        "width_min": {"type": ua.VariantType.Double, "initial": 0.0},
        "width_max": {"type": ua.VariantType.Double, "initial": 0.0},
        "width_sd": {"type": ua.VariantType.Double, "initial": 0.0},
        "width_cv": {"type": ua.VariantType.Double, "initial": 0.0},
        "width_mean": {"type": ua.VariantType.Double, "initial": 0.0},
        "width_sum": {"type": ua.VariantType.Double, "initial": 0.0},
        "width_range": {"type": ua.VariantType.Double, "initial": 0.0},
        "width_samples": {"type": ua.VariantType.Int64, "initial": 0},
        "height_min": {"type": ua.VariantType.Double, "initial": 0.0},
        "height_max": {"type": ua.VariantType.Double, "initial": 0.0},
        "height_sd": {"type": ua.VariantType.Double, "initial": 0.0},
        "height_cv": {"type": ua.VariantType.Double, "initial": 0.0},
        "height_mean": {"type": ua.VariantType.Double, "initial": 0.0},
        "height_sum": {"type": ua.VariantType.Double, "initial": 0.0},
        "height_range": {"type": ua.VariantType.Double, "initial": 0.0},
        "height_samples": {"type": ua.VariantType.Int64, "initial": 0}
    },
    "laboratory_data": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "time": {"type": ua.VariantType.String, "initial": ""},
        "pza_licor": {"type": ua.VariantType.Double, "initial": 0.0},
        "pza_sirope": {"type": ua.VariantType.Double, "initial": 0.0},
        "pza_masa_refino": {"type": ua.VariantType.Double, "initial": 0.0},
        "pza_magma_b": {"type": ua.VariantType.Double, "initial": 0.0},
        "pza_meladura": {"type": ua.VariantType.Double, "initial": 0.0},
        "pza_masa_a": {"type": ua.VariantType.Double, "initial": 0.0},
        "pza_lavado_a": {"type": ua.VariantType.Double, "initial": 0.0},
        "pza_nutsch_a": {"type": ua.VariantType.Double, "initial": 0.0},
        "pza_magma_c": {"type": ua.VariantType.Double, "initial": 0.0},
        "pza_miel_a": {"type": ua.VariantType.Double, "initial": 0.0},
        "pza_masa_b": {"type": ua.VariantType.Double, "initial": 0.0},
        "pza_nutsch_b": {"type": ua.VariantType.Double, "initial": 0.0},
        "pza_cr_des": {"type": ua.VariantType.Double, "initial": 0.0},
        "pza_miel_b": {"type": ua.VariantType.Double, "initial": 0.0},
        "pza_masa_c": {"type": ua.VariantType.Double, "initial": 0.0},
        "pza_nutsch_c": {"type": ua.VariantType.Double, "initial": 0.0},
        "pza_miel_final": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_masa_c": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_cristal_des": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_nutsch_c": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_masa_b": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_masa_a": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_magma_b": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_masa_refino": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_magma_c": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_miel_final": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_nutsch_b": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_miel_b": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_miel_a": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_lavado_a": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_nutsch_a": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_sirope": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_del_licor": {"type": ua.VariantType.Double, "initial": 0.0},
        "bx_meladura": {"type": ua.VariantType.Double, "initial": 0.0},
        "pol_azuc": {"type": ua.VariantType.Double, "initial": 0.0},
        "sol_tota_hda_azu": {"type": ua.VariantType.Double, "initial": 0.0}
    },
    "analysis_results": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "time": {"type": ua.VariantType.String, "initial": ""},
        "mean": {"type": ua.VariantType.Float, "initial": 0.0},
        "cv": {"type": ua.VariantType.Float, "initial": 0.0},
        "pct_fine": {"type": ua.VariantType.Float, "initial": 0.0},
        "pct_small": {"type": ua.VariantType.Float, "initial": 0.0},
        "pct_optimal": {"type": ua.VariantType.Float, "initial": 0.0},
        "pct_large": {"type": ua.VariantType.Float, "initial": 0.0},
        "pct_very_large": {"type": ua.VariantType.Float, "initial": 0.0},
        "ratio_l_to_w": {"type": ua.VariantType.Float, "initial": 0.0},
        "elongated_crystals": {"type": ua.VariantType.Float, "initial": 0.0},
        "pct_powder": {"type": ua.VariantType.Float, "initial": 0.0},
        "historic_report_id": {"type": ua.VariantType.Int64, "initial": 0}
    }
}

# ========================================
# TABLAS DE PARAMETRIZACIÓN (Nodos Dinámicos)
# ========================================
PARAMETRIZATION_TABLES = [
    "crystals_data_parametrization",
    "crystals_data_parametrization_ma",
    "crystals_data_parametrization_cv",
    "crystals_data_parametrization_nw_params",
    "laboratory_parametrization",
    "laboratory_calculated_refino_parametrization",
    "laboratory_calculated_masa_a_parametrization",
    "laboratory_calculated_masa_b_parametrization",
    "laboratory_calculated_masa_c_parametrization"
]

print("🚀 INICIANDO SERVIDOR OPC UA MULTI-FÁBRICA CON PARAMETRIZACIÓN DINÁMICA...")

# Obtener todas las fábricas
print("\n🏭 Consultando fábricas en base de datos...")
ALL_FACTORIES = get_all_factories()
print(f"✅ Se encontraron {len(ALL_FACTORIES)} fábrica(s):")
for factory in ALL_FACTORIES:
    print(f"   - ID={factory['id']}, Code={factory['code']}, Name={factory['name']}")

# Inicializar servidor OPC UA
server = Server()
server.set_endpoint("opc.tcp://0.0.0.0:4840")
server.set_security_policy([ua.SecurityPolicyType.NoSecurity])
server.set_server_name("CrystalsMultiFactoryOPCUAServer")

# Registrar espacio de nombres
namespace = server.register_namespace("CrystalsNamespace")
print(f"\n📝 Namespace registrado: {namespace}")

# Obtener nodo raíz
objects = server.get_objects_node()

# Crear nodos para cada fábrica
created_nodes = {}
total_nodes = 0

for factory in ALL_FACTORIES:
    factory_code = factory['code']
    factory_id = factory['id']
    factory_name = factory['name']
    
    print(f"\n🏭 Creando nodos para fábrica: {factory_code} (ID={factory_id}, {factory_name})")
    
    # Crear objeto de fábrica
    factory_obj = objects.add_object(namespace, factory_code)
    created_nodes[factory_code] = {}
    
    # 1. TABLAS REGULARES (6 tablas con columnas fijas)
    for table_name, columns in NODE_STRUCTURE.items():
        table_obj = factory_obj.add_object(namespace, table_name)
        created_nodes[factory_code][table_name] = {}
        
        print(f"  📊 Tabla: {table_name}")
        for column_name, config in columns.items():
            node_id_string = f"{factory_code}.{table_name}.{column_name}"
            node_id = ua.NodeId(node_id_string, namespace)
            
            var = table_obj.add_variable(
                node_id,
                column_name,
                config["initial"],
                config["type"]
            )
            var.set_writable()
            created_nodes[factory_code][table_name][column_name] = var
            total_nodes += 1
        
        print(f"    ✅ {len(columns)} campos creados")
    
    # 2. TABLAS DE PARAMETRIZACIÓN (9 tablas con nodos dinámicos)
    for param_table in PARAMETRIZATION_TABLES:
        dynamic_nodes = get_parametrization_nodes_for_factory(param_table, factory_id)
        
        if dynamic_nodes:
            table_obj = factory_obj.add_object(namespace, param_table)
            created_nodes[factory_code][param_table] = {}
            
            print(f"  📊 Tabla: {param_table} (parametrización)")
            for node_name, config in dynamic_nodes.items():
                node_id_string = f"{factory_code}.{param_table}.{node_name}"
                node_id = ua.NodeId(node_id_string, namespace)
                
                var = table_obj.add_variable(
                    node_id,
                    node_name,
                    config["initial"],
                    config["type"]
                )
                var.set_writable()
                created_nodes[factory_code][param_table][node_name] = var
                total_nodes += 1
            
            print(f"    ✅ {len(dynamic_nodes)} nodos dinámicos creados")
        else:
            print(f"  ⏭️  Tabla: {param_table} (sin datos de parametrización)")

print(f"\n🎯 Resumen de creación:")
print(f"   - Fábricas: {len(ALL_FACTORIES)}")
print(f"   - Tablas regulares: {len(NODE_STRUCTURE)}")
print(f"   - Tablas parametrización: {len(PARAMETRIZATION_TABLES)}")
print(f"   - Nodos totales: {total_nodes}")
print(f"   - Endpoint: opc.tcp://0.0.0.0:4840")
print(f"   - Namespace: {namespace}")

print("\n✅ Servidor OPC UA multi-fábrica iniciado correctamente")

# Iniciar servidor
server.start()

try:
    print("\n🔍 Servidor en ejecución. Presiona Ctrl+C para detener...")
    while True:
        time.sleep(1)
        
except KeyboardInterrupt:
    print("\n🛑 Deteniendo servidor...")
finally:
    server.stop()
    print("✅ Servidor detenido correctamente")
