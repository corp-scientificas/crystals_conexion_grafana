#!/usr/bin/env python3
"""
Test para verificar estructura de nodos creados por Server OPC UA
"""
import os
import psycopg2
from psycopg2.extras import RealDictCursor

DATABASE_URL = "postgres://postgres.iwmrkcuuhvygchesovwl:Soporte!2025@aws-1-us-east-1.pooler.supabase.com:5432/postgres?sslmode=require"

# Estructura base de nodos (sin prefijo)
NODE_STRUCTURE = {
    "numero": {
        "valor": {"type": "Double", "initial": 0.0}
    },
    "analysis_categories": {
        "id": {"type": "Int64", "initial": 0},
        "historic_reports_id": {"type": "Int64", "initial": 0},
        "batch_number": {"type": "String", "initial": ""},
        "username": {"type": "String", "initial": ""},
        "baking_time": {"type": "Double", "initial": 0.0},
        "mass_number": {"type": "Int64", "initial": 0},
        "time": {"type": "String", "initial": ""}
    },
    "historic_analysis_data": {
        "id": {"type": "Int64", "initial": 0},
        "historic_reports_id": {"type": "Int64", "initial": 0},
        "range_class": {"type": "String", "initial": ""},
        "object_length": {"type": "Double", "initial": 0.0},
        "pct_object_length": {"type": "Double", "initial": 0.0},
        "mean_object_length": {"type": "Double", "initial": 0.0},
        "object_width": {"type": "Double", "initial": 0.0},
        "pct_object_width": {"type": "Double", "initial": 0.0},
        "mean_object_width": {"type": "Double", "initial": 0.0},
        "long_crystals": {"type": "Int64", "initial": 0},
        "time": {"type": "String", "initial": ""}
    },
    "historic_reports": {
        "id": {"type": "Int64", "initial": 0},
        "time": {"type": "String", "initial": ""},
        "calibration_id": {"type": "Int64", "initial": 0},
        "calibration": {"type": "Double", "initial": 0.0},
        "correlation": {"type": "Double", "initial": 0.0},
        "width_min": {"type": "Double", "initial": 0.0},
        "width_max": {"type": "Double", "initial": 0.0},
        "width_sd": {"type": "Double", "initial": 0.0},
        "width_cv": {"type": "Double", "initial": 0.0},
        "width_mean": {"type": "Double", "initial": 0.0},
        "width_sum": {"type": "Double", "initial": 0.0},
        "width_range": {"type": "Double", "initial": 0.0},
        "width_samples": {"type": "Int64", "initial": 0},
        "height_min": {"type": "Double", "initial": 0.0},
        "height_max": {"type": "Double", "initial": 0.0},
        "height_sd": {"type": "Double", "initial": 0.0},
        "height_cv": {"type": "Double", "initial": 0.0},
        "height_mean": {"type": "Double", "initial": 0.0},
        "height_sum": {"type": "Double", "initial": 0.0},
        "height_range": {"type": "Double", "initial": 0.0},
        "height_samples": {"type": "Int64", "initial": 0}
    },
    "laboratory_data": {
        "id": {"type": "Int64", "initial": 0},
        "time": {"type": "String", "initial": ""},
        "pza_licor": {"type": "Double", "initial": 0.0},
        "pza_sirope": {"type": "Double", "initial": 0.0},
        "pza_masa_refino": {"type": "Double", "initial": 0.0},
        "pza_magma_b": {"type": "Double", "initial": 0.0},
        "pza_meladura": {"type": "Double", "initial": 0.0},
        "pza_masa_a": {"type": "Double", "initial": 0.0},
        "pza_lavado_a": {"type": "Double", "initial": 0.0},
        "pza_nutsch_a": {"type": "Double", "initial": 0.0},
        "pza_magma_c": {"type": "Double", "initial": 0.0},
        "pza_miel_a": {"type": "Double", "initial": 0.0},
        "pza_masa_b": {"type": "Double", "initial": 0.0},
        "pza_nutsch_b": {"type": "Double", "initial": 0.0},
        "pza_cr_des": {"type": "Double", "initial": 0.0},
        "pza_miel_b": {"type": "Double", "initial": 0.0},
        "pza_masa_c": {"type": "Double", "initial": 0.0},
        "pza_nutsch_c": {"type": "Double", "initial": 0.0},
        "pza_miel_final": {"type": "Double", "initial": 0.0},
        "bx_masa_c": {"type": "Double", "initial": 0.0},
        "bx_cristal_des": {"type": "Double", "initial": 0.0},
        "bx_nutsch_c": {"type": "Double", "initial": 0.0},
        "bx_masa_b": {"type": "Double", "initial": 0.0},
        "bx_masa_a": {"type": "Double", "initial": 0.0},
        "bx_magma_b": {"type": "Double", "initial": 0.0},
        "bx_masa_refino": {"type": "Double", "initial": 0.0},
        "bx_magma_c": {"type": "Double", "initial": 0.0},
        "bx_miel_final": {"type": "Double", "initial": 0.0},
        "bx_nutsch_b": {"type": "Double", "initial": 0.0},
        "bx_miel_b": {"type": "Double", "initial": 0.0},
        "bx_miel_a": {"type": "Double", "initial": 0.0},
        "bx_lavado_a": {"type": "Double", "initial": 0.0},
        "bx_nutsch_a": {"type": "Double", "initial": 0.0},
        "bx_sirope": {"type": "Double", "initial": 0.0},
        "bx_del_licor": {"type": "Double", "initial": 0.0},
        "bx_meladura": {"type": "Double", "initial": 0.0},
        "pol_azuc": {"type": "Double", "initial": 0.0},
        "sol_tota_hda_azu": {"type": "Double", "initial": 0.0}
    },
    "analysis_results": {
        "id": {"type": "Int64", "initial": 0},
        "time": {"type": "String", "initial": ""},
        "mean": {"type": "Float", "initial": 0.0},
        "cv": {"type": "Float", "initial": 0.0},
        "pct_fine": {"type": "Float", "initial": 0.0},
        "pct_small": {"type": "Float", "initial": 0.0},
        "pct_optimal": {"type": "Float", "initial": 0.0},
        "pct_large": {"type": "Float", "initial": 0.0},
        "pct_very_large": {"type": "Float", "initial": 0.0},
        "ratio_l_to_w": {"type": "Float", "initial": 0.0},
        "elongated_crystals": {"type": "Float", "initial": 0.0},
        "pct_powder": {"type": "Float", "initial": 0.0},
        "historic_report_id": {"type": "Int64", "initial": 0}
    }
}

def get_all_factories():
    """Obtiene todas las fábricas de la base de datos"""
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute("SELECT id, code, name FROM factory ORDER BY id;")
    factories = cursor.fetchall()
    cursor.close()
    conn.close()
    return [dict(factory) for factory in factories]

def simulate_node_creation():
    """Simula la creación de nodos como lo hace el servidor OPC UA"""
    factories = get_all_factories()
    created_nodes = {}
    total_nodes = 0
    
    print("="*80)
    print("TEST SERVER OPC UA - SIMULACIÓN DE CREACIÓN DE NODOS")
    print("="*80)
    print(f"\n🏭 Se encontraron {len(factories)} fábrica(s):\n")
    for factory in factories:
        print(f"   - ID={factory['id']}, Code={factory['code']}, Name={factory['name']}")
    
    print("\n" + "="*80)
    print("CREACIÓN DE NODOS POR FÁBRICA")
    print("="*80)
    
    for factory in factories:
        factory_code = factory['code']
        factory_id = factory['id']
        factory_name = factory['name']
        
        print(f"\n🏭 Fábrica: {factory_code} (ID={factory_id}, {factory_name})")
        print("-" * 80)
        
        created_nodes[factory_code] = {}
        
        for table_name, columns in NODE_STRUCTURE.items():
            created_nodes[factory_code][table_name] = {}
            
            print(f"\n  📊 Tabla: {table_name} ({len(columns)} campos)")
            
            for column_name, config in columns.items():
                # NodeId con prefijo de fábrica: ns=2;s=ALTA.table.column
                node_id_string = f"ns=2;s={factory_code}.{table_name}.{column_name}"
                created_nodes[factory_code][table_name][column_name] = node_id_string
                total_nodes += 1
            
            # Mostrar primeros 3 nodos de la tabla
            sample_nodes = list(created_nodes[factory_code][table_name].items())[:3]
            for col_name, node_id in sample_nodes:
                print(f"      {col_name:25s} → {node_id}")
            if len(columns) > 3:
                print(f"      ... ({len(columns) - 3} campos más)")
    
    print("\n" + "="*80)
    print("RESUMEN DE CREACIÓN")
    print("="*80)
    print(f"\n   - Fábricas: {len(factories)}")
    print(f"   - Tablas por fábrica: {len(NODE_STRUCTURE)}")
    fields_per_factory = sum(len(cols) for cols in NODE_STRUCTURE.values())
    print(f"   - Campos por fábrica: {fields_per_factory}")
    print(f"   - Nodos totales: {total_nodes}")
    print(f"   - Cálculo: {len(factories)} fábricas × {fields_per_factory} campos = {total_nodes} nodos")
    print(f"   - Endpoint: opc.tcp://0.0.0.0:4840")
    print(f"   - Namespace: 2 (CrystalsNamespace)")
    
    return factories, created_nodes, total_nodes

# Ejecutar simulación
print("\n")
factories, created_nodes, total_nodes = simulate_node_creation()

# Mostrar estructura completa de nodos para una fábrica
print("\n" + "="*80)
print("EJEMPLO COMPLETO: TODOS LOS NODOS DE UNA FÁBRICA")
print("="*80)
first_factory = list(created_nodes.keys())[0]
print(f"\n🏭 FÁBRICA: {first_factory.upper()}\n")

for table_name, columns in created_nodes[first_factory].items():
    print(f"📋 {table_name} ({len(columns)} campos):")
    for col_name, node_id in columns.items():
        print(f"   {col_name:30s} → {node_id}")
    print()

# Verificar consistencia de formato
print("="*80)
print("VERIFICACIÓN DE FORMATO DE NODE_IDS")
print("="*80)
print("\nVerificando que todos los NodeIds sigan el formato: ns=2;s=FACTORY_CODE.table.column\n")

format_ok = True
for factory_code, tables in created_nodes.items():
    for table_name, columns in tables.items():
        for col_name, node_id in columns.items():
            expected_prefix = f"ns=2;s={factory_code}."
            if not node_id.startswith(expected_prefix):
                print(f"❌ ERROR: {node_id} no comienza con {expected_prefix}")
                format_ok = False

if format_ok:
    print("✅ Todos los NodeIds tienen el formato correcto")
    print(f"   Patrón verificado: ns=2;s=FACTORY_CODE.table.column")
    print(f"   Ejemplo: {list(created_nodes[first_factory]['laboratory_data'].values())[0]}")
else:
    print("❌ Se encontraron errores en el formato")

print("\n" + "="*80)
