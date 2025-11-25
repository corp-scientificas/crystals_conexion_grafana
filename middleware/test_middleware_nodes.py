#!/usr/bin/env python3
"""
Test para verificar NODE_MAPS generados por middleware
"""
import os
import sys
import psycopg2
from psycopg2.extras import RealDictCursor

DATABASE_URL = "postgres://postgres.iwmrkcuuhvygchesovwl:Soporte!2025@aws-1-us-east-1.pooler.supabase.com:5432/postgres?sslmode=require"

# NODE_MAP base (sin prefijo de fábrica)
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

def create_node_map_for_factory(factory_code):
    """Crea un NODE_MAP con prefijo de código de fábrica"""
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
    factories = get_all_factories()
    factory_node_maps = {}
    
    print("="*80)
    print("TEST MIDDLEWARE - GENERACIÓN DE NODE_MAPS")
    print("="*80)
    print(f"\n🏭 Construyendo NODE_MAPs para {len(factories)} fábrica(s)...\n")
    
    for factory in factories:
        factory_code = factory['code']
        factory_node_maps[factory_code] = create_node_map_for_factory(factory_code)
        
        # Contar nodos
        node_count = sum(len(columns) for columns in factory_node_maps[factory_code].values())
        print(f"   ✅ {factory_code} (ID={factory['id']}, {factory['name']}): {node_count} nodos")
    
    total_nodes = len(factories) * sum(len(columns) for columns in NODE_MAP.values())
    print(f"\n📊 Total de nodos OPC UA a monitorear: {total_nodes}")
    print(f"    ({len(factories)} fábricas × {sum(len(columns) for columns in NODE_MAP.values())} campos)")
    
    return factories, factory_node_maps

# Ejecutar prueba
print("\n")
factories, factory_node_maps = build_factory_node_maps()

# Mostrar ejemplos de nodos generados
print("\n" + "="*80)
print("EJEMPLOS DE NODE_IDS GENERADOS POR TABLA")
print("="*80)

# Mostrar 3 ejemplos por fábrica de cada tabla
for factory_code in factory_node_maps.keys():
    print(f"\n🏭 FÁBRICA: {factory_code.upper()}")
    print("-" * 80)
    
    for table_name, columns in factory_node_maps[factory_code].items():
        print(f"\n  📋 {table_name} ({len(columns)} campos):")
        # Mostrar primeros 3 campos
        for i, (column_name, node_id) in enumerate(list(columns.items())[:3]):
            print(f"      {column_name:25s} → {node_id}")
        if len(columns) > 3:
            print(f"      ... ({len(columns) - 3} campos más)")

# Verificar estructura de FACTORY_NODE_MAPS
print("\n" + "="*80)
print("RESUMEN DE ESTRUCTURA FACTORY_NODE_MAPS")
print("="*80)
print(f"\nClaves principales: {list(factory_node_maps.keys())}")
for factory_code in factory_node_maps.keys():
    print(f"\n  {factory_code}:")
    print(f"    - Tablas: {list(factory_node_maps[factory_code].keys())}")
    for table_name in factory_node_maps[factory_code].keys():
        num_columns = len(factory_node_maps[factory_code][table_name])
        print(f"      * {table_name}: {num_columns} campos")

print("\n" + "="*80)
