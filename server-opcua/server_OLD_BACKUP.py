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

# ========================================
# ESTRUCTURA BASE DE NODOS (SIN PREFIJO)
# ========================================
# Esta estructura se replicará para cada fábrica con el prefijo CODE.
NODE_STRUCTURE = {
    # Tabla de prueba simple
    "numero": {
        "valor": {"type": ua.VariantType.Double, "initial": 0.0}
    },
    
    # === TABLAS PRINCIPALES ===
    
    # Categorías de análisis (batch/lote información)
    "analysis_categories": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "historic_reports_id": {"type": ua.VariantType.Int64, "initial": 0},
        "batch_number": {"type": ua.VariantType.String, "initial": ""},
        "username": {"type": ua.VariantType.String, "initial": ""},
        "baking_time": {"type": ua.VariantType.Double, "initial": 0.0},
        "mass_number": {"type": ua.VariantType.Int64, "initial": 0},
        "time": {"type": ua.VariantType.String, "initial": ""}
    },
    
    # Datos históricos de análisis de cristales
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
    
    # Reportes históricos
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
    
    # Datos de laboratorio (azúcar - pureza y brix)
    "laboratory_data": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "time": {"type": ua.VariantType.String, "initial": ""},
        # Pureza (PZA)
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
        # Brix (BX)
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
        # Otros
        "pol_azuc": {"type": ua.VariantType.Double, "initial": 0.0},
        "sol_tota_hda_azu": {"type": ua.VariantType.Double, "initial": 0.0}
    },
    
    # Resultados de análisis (métricas calculadas)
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
    },
    
    # ===== NUEVAS TABLAS - CRYSTALS PARAMETRIZATION =====
    "crystals_data_parametrization": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "factory_id": {"type": ua.VariantType.Int64, "initial": 0},
        "time": {"type": ua.VariantType.String, "initial": ""},
        "created_at": {"type": ua.VariantType.String, "initial": ""},
        "target_size": {"type": ua.VariantType.Double, "initial": 0.0},
        "min_size": {"type": ua.VariantType.Double, "initial": 0.0},
        "max_size": {"type": ua.VariantType.Double, "initial": 0.0},
        "target_cv": {"type": ua.VariantType.Double, "initial": 0.0},
        "temperature": {"type": ua.VariantType.Double, "initial": 0.0},
        "supersaturation": {"type": ua.VariantType.Double, "initial": 0.0},
        "growth_rate": {"type": ua.VariantType.Double, "initial": 0.0},
        "nucleation_rate": {"type": ua.VariantType.Double, "initial": 0.0},
        "agitation_speed": {"type": ua.VariantType.Double, "initial": 0.0},
        "residence_time": {"type": ua.VariantType.Double, "initial": 0.0}
    },
    "crystals_data_parametrization_ma": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "factory_id": {"type": ua.VariantType.Int64, "initial": 0},
        "time": {"type": ua.VariantType.String, "initial": ""},
        "created_at": {"type": ua.VariantType.String, "initial": ""},
        "ma_window": {"type": ua.VariantType.Int64, "initial": 0},
        "ma_mean_size": {"type": ua.VariantType.Double, "initial": 0.0},
        "ma_cv": {"type": ua.VariantType.Double, "initial": 0.0},
        "ma_pct_optimal": {"type": ua.VariantType.Double, "initial": 0.0},
        "ma_temperature": {"type": ua.VariantType.Double, "initial": 0.0},
        "ma_supersaturation": {"type": ua.VariantType.Double, "initial": 0.0},
        "ma_growth_rate": {"type": ua.VariantType.Double, "initial": 0.0},
        "ma_agitation": {"type": ua.VariantType.Double, "initial": 0.0}
    },
    "crystals_data_parametrization_cv": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "factory_id": {"type": ua.VariantType.Int64, "initial": 0},
        "time": {"type": ua.VariantType.String, "initial": ""},
        "created_at": {"type": ua.VariantType.String, "initial": ""},
        "cv_target": {"type": ua.VariantType.Double, "initial": 0.0},
        "cv_current": {"type": ua.VariantType.Double, "initial": 0.0},
        "cv_min": {"type": ua.VariantType.Double, "initial": 0.0},
        "cv_max": {"type": ua.VariantType.Double, "initial": 0.0},
        "cv_deviation": {"type": ua.VariantType.Double, "initial": 0.0},
        "cv_trend": {"type": ua.VariantType.Double, "initial": 0.0},
        "cv_stability_index": {"type": ua.VariantType.Double, "initial": 0.0},
        "quality_score": {"type": ua.VariantType.Double, "initial": 0.0}
    },
    "crystals_data_parametrization_nw_params": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "factory_id": {"type": ua.VariantType.Int64, "initial": 0},
        "time": {"type": ua.VariantType.String, "initial": ""},
        "created_at": {"type": ua.VariantType.String, "initial": ""},
        "nw_input_layer": {"type": ua.VariantType.Int64, "initial": 0},
        "nw_hidden_layers": {"type": ua.VariantType.Int64, "initial": 0},
        "nw_output_layer": {"type": ua.VariantType.Int64, "initial": 0},
        "nw_learning_rate": {"type": ua.VariantType.Double, "initial": 0.0},
        "nw_epochs": {"type": ua.VariantType.Int64, "initial": 0},
        "nw_batch_size": {"type": ua.VariantType.Int64, "initial": 0},
        "nw_accuracy": {"type": ua.VariantType.Double, "initial": 0.0},
        "nw_loss": {"type": ua.VariantType.Double, "initial": 0.0},
        "nw_prediction": {"type": ua.VariantType.Double, "initial": 0.0},
        "nw_confidence": {"type": ua.VariantType.Double, "initial": 0.0}
    },
    
    # ===== NUEVAS TABLAS - LABORATORY PARAMETRIZATION =====
    "laboratory_parametrization": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "factory_id": {"type": ua.VariantType.Int64, "initial": 0},
        "time": {"type": ua.VariantType.String, "initial": ""},
        "created_at": {"type": ua.VariantType.String, "initial": ""},
        "sample_id": {"type": ua.VariantType.String, "initial": ""},
        "batch_number": {"type": ua.VariantType.String, "initial": ""},
        "operator": {"type": ua.VariantType.String, "initial": ""},
        "temperature": {"type": ua.VariantType.Double, "initial": 0.0},
        "ph_level": {"type": ua.VariantType.Double, "initial": 0.0},
        "density": {"type": ua.VariantType.Double, "initial": 0.0},
        "viscosity": {"type": ua.VariantType.Double, "initial": 0.0},
        "color_index": {"type": ua.VariantType.Double, "initial": 0.0},
        "turbidity": {"type": ua.VariantType.Double, "initial": 0.0},
        "conductivity": {"type": ua.VariantType.Double, "initial": 0.0}
    },
    "laboratory_calculated_refino_parametrization": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "factory_id": {"type": ua.VariantType.Int64, "initial": 0},
        "time": {"type": ua.VariantType.String, "initial": ""},
        "created_at": {"type": ua.VariantType.String, "initial": ""},
        "refino_efficiency": {"type": ua.VariantType.Double, "initial": 0.0},
        "refino_yield": {"type": ua.VariantType.Double, "initial": 0.0},
        "refino_purity": {"type": ua.VariantType.Double, "initial": 0.0},
        "refino_loss": {"type": ua.VariantType.Double, "initial": 0.0},
        "refino_recovery": {"type": ua.VariantType.Double, "initial": 0.0},
        "refino_quality_index": {"type": ua.VariantType.Double, "initial": 0.0},
        "refino_cost_per_ton": {"type": ua.VariantType.Double, "initial": 0.0},
        "refino_throughput": {"type": ua.VariantType.Double, "initial": 0.0}
    },
    "laboratory_calculated_masa_a_parametrization": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "factory_id": {"type": ua.VariantType.Int64, "initial": 0},
        "time": {"type": ua.VariantType.String, "initial": ""},
        "created_at": {"type": ua.VariantType.String, "initial": ""},
        "masa_a_purity": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_a_brix": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_a_pol": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_a_yield": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_a_crystal_content": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_a_mother_liquor": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_a_exhaustion": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_a_efficiency": {"type": ua.VariantType.Double, "initial": 0.0}
    },
    "laboratory_calculated_masa_b_parametrization": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "factory_id": {"type": ua.VariantType.Int64, "initial": 0},
        "time": {"type": ua.VariantType.String, "initial": ""},
        "created_at": {"type": ua.VariantType.String, "initial": ""},
        "masa_b_purity": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_b_brix": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_b_pol": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_b_yield": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_b_crystal_content": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_b_mother_liquor": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_b_exhaustion": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_b_efficiency": {"type": ua.VariantType.Double, "initial": 0.0}
    },
    "laboratory_calculated_masa_c_parametrization": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "factory_id": {"type": ua.VariantType.Int64, "initial": 0},
        "time": {"type": ua.VariantType.String, "initial": ""},
        "created_at": {"type": ua.VariantType.String, "initial": ""},
        "masa_c_purity": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_c_brix": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_c_pol": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_c_yield": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_c_crystal_content": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_c_mother_liquor": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_c_exhaustion": {"type": ua.VariantType.Double, "initial": 0.0},
        "masa_c_efficiency": {"type": ua.VariantType.Double, "initial": 0.0}
    }
}

print("🚀 INICIANDO SERVIDOR OPC UA MULTI-FÁBRICA...")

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

# Obtener nodo raíz de objetos
objects = server.get_objects_node()

# ========================================
# CREAR NODOS PARA TODAS LAS FÁBRICAS
# ========================================
created_nodes = {}  # {factory_code: {table_name: {column_name: node}}}
node_values_cache = {}  # {factory_code: {table_name: {column_name: value}}}
total_nodes = 0

for factory in ALL_FACTORIES:
    factory_code = factory['code']
    factory_id = factory['id']
    factory_name = factory['name']
    
    print(f"\n🏭 Creando nodos para fábrica: {factory_code} (ID={factory_id}, {factory_name})")
    
    created_nodes[factory_code] = {}
    node_values_cache[factory_code] = {}
    
    for table_name, columns in NODE_STRUCTURE.items():
        print(f"  📊 Tabla: {table_name}")
        
        # Crear objeto para la tabla de esta fábrica
        # Ejemplo: ALTA_laboratory_data
        factory_table_name = f"{factory_code}_{table_name}"
        table_obj = objects.add_object(namespace, factory_table_name)
        
        created_nodes[factory_code][table_name] = {}
        node_values_cache[factory_code][table_name] = {}
        
        for column_name, config in columns.items():
            # Crear NodeId con prefijo de fábrica: ns=2;s=ALTA.table.column
            node_id_string = f"{factory_code}.{table_name}.{column_name}"
            node_id = ua.NodeId(node_id_string, namespace)
            
            # Crear variable con tipo y valor inicial
            var = table_obj.add_variable(
                node_id,
                column_name,
                config["initial"],
                config["type"]
            )
            var.set_writable()
            
            created_nodes[factory_code][table_name][column_name] = var
            node_values_cache[factory_code][table_name][column_name] = config["initial"]
            total_nodes += 1
        
        print(f"    ✅ {len(columns)} campos creados")

print(f"\n🎯 Resumen de creación:")
print(f"   - Fábricas: {len(ALL_FACTORIES)}")
print(f"   - Tablas por fábrica: {len(NODE_STRUCTURE)}")
print(f"   - Nodos totales: {total_nodes} ({len(ALL_FACTORIES)} × {total_nodes // len(ALL_FACTORIES)} campos)")
print(f"   - Endpoint: opc.tcp://0.0.0.0:4840")
print(f"   - Namespace: {namespace}")

# Iniciar servidor
server.start()
print("\n✅ Servidor OPC UA multi-fábrica iniciado correctamente")

# ========================================
# MONITOREO DE CAMBIOS EN TIEMPO REAL
# ========================================
try:
    print("\n🔍 Iniciando monitoreo activo de cambios...")
    print("💡 Los cambios se mostrarán en TIEMPO REAL cuando ocurran\n")
    
    monitor_count = 0
    last_report_time = datetime.now()
    changes_detected = 0
    
    while True:
        monitor_count += 1
        timestamp = datetime.now()
        changes_in_this_cycle = []
        
        # Revisar TODOS los nodos de TODAS las fábricas
        for factory_code, factory_tables in created_nodes.items():
            for table_name, table_nodes in factory_tables.items():
                for column_name, node in table_nodes.items():
                    try:
                        current_value = node.get_value()
                        cached_value = node_values_cache[factory_code][table_name][column_name]
                        
                        # Detectar cambio
                        if current_value != cached_value:
                            changes_detected += 1
                            # Actualizar cache
                            node_values_cache[factory_code][table_name][column_name] = current_value
                            
                            # Formatear valor
                            if isinstance(current_value, float):
                                value_str = f"{current_value:.2f}"
                            else:
                                value_str = str(current_value)
                            
                            # Registrar cambio
                            change_info = {
                                "factory": factory_code,
                                "table": table_name,
                                "column": column_name,
                                "old_value": cached_value,
                                "new_value": current_value,
                                "value_str": value_str
                            }
                            changes_in_this_cycle.append(change_info)
                            
                    except Exception as e:
                        # Ignorar errores silenciosamente
                        pass
        
        # Mostrar cambios EN TIEMPO REAL
        if changes_in_this_cycle:
            print(f"\n🔔 [{timestamp.strftime('%H:%M:%S')}] ¡CAMBIOS DETECTADOS!")
            print("━" * 70)
            for change in changes_in_this_cycle:
                old_val = change['old_value']
                
                # Formatear valor anterior
                if isinstance(old_val, float):
                    old_str = f"{old_val:.2f}"
                else:
                    old_str = str(old_val)
                
                print(f"  🏭 {change['factory']}.{change['table']}.{change['column']}")
                print(f"     Anterior: {old_str} → Nuevo: {change['value_str']}")
            
            print(f"\n✅ Total de cambios en este ciclo: {len(changes_in_this_cycle)}")
            print(f"📊 Total acumulado: {changes_detected} cambios desde el inicio")
            print("━" * 70)
        
        # Reporte periódico de estado (cada 2 minutos)
        if (timestamp - last_report_time).seconds >= 120:
            print(f"\n📊 [{timestamp.strftime('%H:%M:%S')}] Reporte de estado:")
            print(f"   ⏱️  Tiempo activo: ~{monitor_count * 2} segundos")
            print(f"   🔄 Total de cambios detectados: {changes_detected}")
            print(f"   🏭 Fábricas monitoreadas: {len(ALL_FACTORIES)}")
            print(f"   📊 Nodos totales: {total_nodes}")
            last_report_time = timestamp
        
        # Esperar 2 segundos antes del próximo ciclo
        time.sleep(2)

except KeyboardInterrupt:
    print("\n\n🛑 Cerrando servidor OPC UA...")
finally:
    server.stop()
    print("✅ Servidor cerrado correctamente")
    print(f"📊 Total de cambios procesados: {changes_detected}")
