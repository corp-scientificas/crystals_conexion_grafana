from opcua import Server, ua
from datetime import datetime
import time

# Configuración de tablas y nodos con tipos de datos correctos
# Estructura: "tabla": {"columna": {"type": ua.VariantType, "initial": valor}}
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
    }
    # 
    # NOTA: Solo 6 tablas principales definidas
    # Los chunks de TimescaleDB NO necesitan definirse explícitamente aquí
    # El middleware los mapea automáticamente a las tablas principales
    #
    # Mapeo automático de chunks:
    # - _hyper_2_X_chunk  -> numero (hypertable_id=2)
    # - _hyper_12_X_chunk -> analysis_categories (hypertable_id=12)
    # - _hyper_17_X_chunk -> historic_analysis_data (hypertable_id=17)
    # - _hyper_20_X_chunk -> laboratory_data (hypertable_id=20)
    # - _hyper_24_X_chunk -> historic_reports (hypertable_id=24)
    # - _hyper_26_X_chunk -> analysis_results (hypertable_id=26)
}

print("🚀 INICIANDO SERVIDOR OPC UA MULTI-TABLA...")

# Inicializar servidor OPC UA
server = Server()
server.set_endpoint("opc.tcp://0.0.0.0:4840")
server.set_security_policy([ua.SecurityPolicyType.NoSecurity])
server.set_server_name("CrystalsMultiTableOPCUAServer")

# Registrar espacio de nombres
namespace = server.register_namespace("CrystalsNamespace")
print(f"📝 Namespace registrado: {namespace}")

# Obtener nodo raíz de objetos
objects = server.get_objects_node()

# Crear estructura de nodos para todas las tablas
created_nodes = {}
node_values_cache = {}  # Cache para detectar cambios
total_nodes = 0

for table_name, columns in NODE_STRUCTURE.items():
    print(f"\n📊 Creando nodos para tabla: {table_name}")
    
    # Crear objeto para la tabla
    table_obj = objects.add_object(namespace, table_name)
    created_nodes[table_name] = {}
    node_values_cache[table_name] = {}
    
    for column_name, config in columns.items():
        # Crear NodeId explícito: ns=2;s=table.column
        node_id_string = f"{table_name}.{column_name}"
        node_id = ua.NodeId(node_id_string, namespace)
        
        # Crear variable con tipo y valor inicial específicos
        var = table_obj.add_variable(
            node_id, 
            column_name, 
            config["initial"], 
            config["type"]
        )
        var.set_writable()  # Hacer la variable escribible
        
        created_nodes[table_name][column_name] = var
        # Inicializar cache con valor inicial
        node_values_cache[table_name][column_name] = config["initial"]
        total_nodes += 1
        
        print(f"  ✅ {node_id_string} → {var.nodeid} (tipo: {config['type'].name})")

print(f"\n🎯 Resumen de creación:")
print(f"   - Tablas configuradas: {len(NODE_STRUCTURE)}")
print(f"   - Nodos creados: {total_nodes}")
print(f"   - Endpoint: opc.tcp://0.0.0.0:4840")
print(f"   - Namespace: {namespace}")
print(f"   - Seguridad: None (desarrollo)")

# Iniciar servidor
server.start()
print("\n✅ Servidor OPC UA multi-tabla iniciado correctamente")

try:
    # Bucle de monitoreo con detección de cambios en tiempo real
    print("\n🔍 Iniciando monitoreo activo de cambios...")
    print("💡 Los cambios se mostrarán en TIEMPO REAL cuando ocurran\n")
    
    monitor_count = 0
    last_report_time = datetime.now()
    changes_detected = 0
    
    while True:
        monitor_count += 1
        timestamp = datetime.now()
        changes_in_this_cycle = []
        
        # Revisar TODOS los nodos en cada ciclo para detectar cambios
        for table_name, table_nodes in created_nodes.items():
            for column_name, node in table_nodes.items():
                try:
                    current_value = node.get_value()
                    cached_value = node_values_cache[table_name][column_name]
                    
                    # Detectar si el valor cambió
                    if current_value != cached_value:
                        changes_detected += 1
                        # Actualizar cache
                        node_values_cache[table_name][column_name] = current_value
                        
                        # Formatear valor para mostrar
                        if isinstance(current_value, float):
                            value_str = f"{current_value:.2f}"
                        else:
                            value_str = str(current_value)
                        
                        # Registrar cambio
                        change_info = {
                            "table": table_name,
                            "column": column_name,
                            "old_value": cached_value,
                            "new_value": current_value,
                            "value_str": value_str
                        }
                        changes_in_this_cycle.append(change_info)
                        
                except Exception as e:
                    # Ignorar errores de lectura silenciosamente
                    pass
        
        # Mostrar cambios detectados EN TIEMPO REAL
        if changes_in_this_cycle:
            print(f"\n🔔 [{timestamp.strftime('%H:%M:%S')}] ¡CAMBIOS DETECTADOS!")
            print("━" * 70)
            for change in changes_in_this_cycle:
                old_val = change['old_value']
                new_val = change['new_value']
                
                # Formatear valores anteriores
                if isinstance(old_val, float):
                    old_str = f"{old_val:.2f}"
                else:
                    old_str = str(old_val)
                
                print(f"  � {change['table']}.{change['column']}")
                print(f"     Anterior: {old_str} → Nuevo: {change['value_str']}")
            
            print(f"\n✅ Total de cambios en este ciclo: {len(changes_in_this_cycle)}")
            print(f"📊 Total acumulado: {changes_detected} cambios desde el inicio")
            print("━" * 70)
        
        # Reporte periódico de estado (cada 2 minutos)
        if (timestamp - last_report_time).seconds >= 120:
            print(f"\n📊 [{timestamp.strftime('%H:%M:%S')}] Reporte de estado:")
            print(f"   ⏱️  Tiempo activo: ~{monitor_count * 2} segundos")
            print(f"   🔄 Cambios detectados: {changes_detected}")
            print(f"   📡 Nodos monitoreados: {total_nodes}")
            print(f"   ✅ Servidor funcionando correctamente")
            last_report_time = timestamp
        
        time.sleep(2)  # Revisar cada 2 segundos para mejor respuesta
        
except KeyboardInterrupt:
    print(f"\n🛑 Señal de interrupción recibida...")
    print(f"   Iteraciones de monitoreo: {monitor_count}")
    print(f"   Tiempo activo: ~{monitor_count * 5} segundos")
    
finally:
    print("🔧 Deteniendo servidor OPC UA...")
    server.stop()
    print("✅ Servidor OPC UA detenido correctamente")
    print("👋 ¡Hasta luego!")