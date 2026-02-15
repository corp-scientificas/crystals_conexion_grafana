#!/usr/bin/env python3
"""
Generador Automatico de Configuracion Multi-Fabrica
Genera config.docker.yaml con:
- 91 campos base (6 tablas regulares) x N fabricas
- Nodos dinamicos de parametrizacion (9 tablas) x N fabricas
"""
import os
import psycopg2
from psycopg2.extras import RealDictCursor

DATABASE_URL = "postgres://postgres.iwmrkcuuhvygchesovwl:Soporte!2025@aws-1-us-east-1.pooler.supabase.com:5432/postgres?sslmode=require"

# Tablas de parametrizacion (nodos dinamicos)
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

# 91 campos base (sin prefijo de fabrica)
BASE_TAGS = [
    {"table": "numero", "field": "valor", "proceso": "general", "unidad": "value"},
    {"table": "analysis_categories", "field": "id", "proceso": "analisis_categorias", "unidad": "count"},
    {"table": "analysis_categories", "field": "historic_reports_id", "proceso": "analisis_categorias", "unidad": "count"},
    {"table": "analysis_categories", "field": "batch_number", "proceso": "analisis_categorias", "unidad": "text"},
    {"table": "analysis_categories", "field": "username", "proceso": "analisis_categorias", "unidad": "text"},
    {"table": "analysis_categories", "field": "baking_time", "proceso": "analisis_categorias", "unidad": "seconds"},
    {"table": "analysis_categories", "field": "mass_number", "proceso": "analisis_categorias", "unidad": "count"},
    {"table": "analysis_categories", "field": "time", "proceso": "analisis_categorias", "unidad": "timestamp"},
    {"table": "historic_analysis_data", "field": "id", "proceso": "analisis_historico", "unidad": "count"},
    {"table": "historic_analysis_data", "field": "historic_reports_id", "proceso": "analisis_historico", "unidad": "count"},
    {"table": "historic_analysis_data", "field": "range_class", "proceso": "analisis_historico", "unidad": "text"},
    {"table": "historic_analysis_data", "field": "object_length", "proceso": "analisis_historico", "unidad": "mm"},
    {"table": "historic_analysis_data", "field": "pct_object_length", "proceso": "analisis_historico", "unidad": "percent"},
    {"table": "historic_analysis_data", "field": "mean_object_length", "proceso": "analisis_historico", "unidad": "mm"},
    {"table": "historic_analysis_data", "field": "object_width", "proceso": "analisis_historico", "unidad": "mm"},
    {"table": "historic_analysis_data", "field": "pct_object_width", "proceso": "analisis_historico", "unidad": "percent"},
    {"table": "historic_analysis_data", "field": "mean_object_width", "proceso": "analisis_historico", "unidad": "mm"},
    {"table": "historic_analysis_data", "field": "long_crystals", "proceso": "analisis_historico", "unidad": "count"},
    {"table": "historic_analysis_data", "field": "time", "proceso": "analisis_historico", "unidad": "timestamp"},
    {"table": "historic_reports", "field": "id", "proceso": "reportes_historicos", "unidad": "count"},
    {"table": "historic_reports", "field": "time", "proceso": "reportes_historicos", "unidad": "timestamp"},
    {"table": "historic_reports", "field": "calibration_id", "proceso": "reportes_historicos", "unidad": "count"},
    {"table": "historic_reports", "field": "calibration", "proceso": "reportes_historicos", "unidad": "factor"},
    {"table": "historic_reports", "field": "correlation", "proceso": "reportes_historicos", "unidad": "factor"},
    {"table": "historic_reports", "field": "width_min", "proceso": "reportes_historicos", "unidad": "mm"},
    {"table": "historic_reports", "field": "width_max", "proceso": "reportes_historicos", "unidad": "mm"},
    {"table": "historic_reports", "field": "width_sd", "proceso": "reportes_historicos", "unidad": "mm"},
    {"table": "historic_reports", "field": "width_cv", "proceso": "reportes_historicos", "unidad": "percent"},
    {"table": "historic_reports", "field": "width_mean", "proceso": "reportes_historicos", "unidad": "mm"},
    {"table": "historic_reports", "field": "width_sum", "proceso": "reportes_historicos", "unidad": "mm"},
    {"table": "historic_reports", "field": "width_range", "proceso": "reportes_historicos", "unidad": "mm"},
    {"table": "historic_reports", "field": "width_samples", "proceso": "reportes_historicos", "unidad": "count"},
    {"table": "historic_reports", "field": "height_min", "proceso": "reportes_historicos", "unidad": "mm"},
    {"table": "historic_reports", "field": "height_max", "proceso": "reportes_historicos", "unidad": "mm"},
    {"table": "historic_reports", "field": "height_sd", "proceso": "reportes_historicos", "unidad": "mm"},
    {"table": "historic_reports", "field": "height_cv", "proceso": "reportes_historicos", "unidad": "percent"},
    {"table": "historic_reports", "field": "height_mean", "proceso": "reportes_historicos", "unidad": "mm"},
    {"table": "historic_reports", "field": "height_sum", "proceso": "reportes_historicos", "unidad": "mm"},
    {"table": "historic_reports", "field": "height_range", "proceso": "reportes_historicos", "unidad": "mm"},
    {"table": "historic_reports", "field": "height_samples", "proceso": "reportes_historicos", "unidad": "count"},
    {"table": "laboratory_data", "field": "id", "proceso": "laboratorio", "unidad": "count"},
    {"table": "laboratory_data", "field": "time", "proceso": "laboratorio", "unidad": "timestamp"},
    {"table": "laboratory_data", "field": "pza_licor", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "pza_sirope", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "pza_masa_refino", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "pza_magma_b", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "pza_meladura", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "pza_masa_a", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "pza_lavado_a", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "pza_nutsch_a", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "pza_magma_c", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "pza_miel_a", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "pza_masa_b", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "pza_nutsch_b", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "pza_cr_des", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "pza_miel_b", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "pza_masa_c", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "pza_nutsch_c", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "pza_miel_final", "proceso": "laboratorio_pureza", "unidad": "percent"},
    {"table": "laboratory_data", "field": "bx_masa_c", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "bx_cristal_des", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "bx_nutsch_c", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "bx_masa_b", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "bx_masa_a", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "bx_magma_b", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "bx_masa_refino", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "bx_magma_c", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "bx_miel_final", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "bx_nutsch_b", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "bx_miel_b", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "bx_miel_a", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "bx_lavado_a", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "bx_nutsch_a", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "bx_sirope", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "bx_del_licor", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "bx_meladura", "proceso": "laboratorio_brix", "unidad": "brix"},
    {"table": "laboratory_data", "field": "pol_azuc", "proceso": "laboratorio", "unidad": "percent"},
    {"table": "laboratory_data", "field": "sol_tota_hda_azu", "proceso": "laboratorio", "unidad": "percent"},
    {"table": "analysis_results", "field": "id", "proceso": "resultados_analisis", "unidad": "count"},
    {"table": "analysis_results", "field": "time", "proceso": "resultados_analisis", "unidad": "timestamp"},
    {"table": "analysis_results", "field": "mean", "proceso": "resultados_analisis", "unidad": "mm"},
    {"table": "analysis_results", "field": "cv", "proceso": "resultados_analisis", "unidad": "percent"},
    {"table": "analysis_results", "field": "pct_fine", "proceso": "resultados_analisis", "unidad": "percent"},
    {"table": "analysis_results", "field": "pct_small", "proceso": "resultados_analisis", "unidad": "percent"},
    {"table": "analysis_results", "field": "pct_optimal", "proceso": "resultados_analisis", "unidad": "percent"},
    {"table": "analysis_results", "field": "pct_large", "proceso": "resultados_analisis", "unidad": "percent"},
    {"table": "analysis_results", "field": "pct_very_large", "proceso": "resultados_analisis", "unidad": "percent"},
    {"table": "analysis_results", "field": "ratio_l_to_w", "proceso": "resultados_analisis", "unidad": "ratio"},
    {"table": "analysis_results", "field": "elongated_crystals", "proceso": "resultados_analisis", "unidad": "percent"},
    {"table": "analysis_results", "field": "pct_powder", "proceso": "resultados_analisis", "unidad": "percent"},
    {"table": "analysis_results", "field": "historic_report_id", "proceso": "resultados_analisis", "unidad": "count"},
]

def get_all_factories():
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute("SELECT id, code, name FROM factory ORDER BY id;")
    factories = cursor.fetchall()
    cursor.close()
    conn.close()
    return [dict(f) for f in factories]

def get_parametrization_nodes_for_factory(table_name, factory_id):
    """
    Consulta la BD para obtener combinaciones de parameter + categoria
    y retorna tags dinamicos para el YAML
    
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
        
        # Generar tags dinamicos
        dynamic_tags = []
        
        for row in combinations:
            param_value = row['param_value'].strip() if row['param_value'] else ''
            categoria = row['categoria'].strip().lower() if row['categoria'] else ''
            
            if not param_value or not categoria:
                continue
            
            # Crear 2 tags por combinacion: _from y _to
            base_node = f"{param_value}.{categoria}"
            
            dynamic_tags.append({
                "node_suffix": f"{base_node}.from",
                "alias_suffix": f"{param_value}_{categoria}_from",
                "unidad": "value"
            })
            
            dynamic_tags.append({
                "node_suffix": f"{base_node}.to",
                "alias_suffix": f"{param_value}_{categoria}_to",
                "unidad": "value"
            })
        
        return dynamic_tags
        
    except Exception as e:
        print(f"  ⚠️  Error obteniendo nodos de {table_name}_p{factory_id}: {e}")
        return []

print("="*80)
print("GENERADOR AUTOMATICO MULTI-FABRICA CON PARAMETRIZACION DINAMICA")
print("="*80)

factories = get_all_factories()
print(f"\n🏭 Fabricas encontradas: {len(factories)}")
for f in factories:
    print(f"  - {f['code']} (ID={f['id']}, {f['name']})")

print(f"\n📊 Configuracion base:")
print(f"  - Tablas regulares: 6 tablas × 91 campos")
print(f"  - Tablas parametrizacion: {len(PARAMETRIZATION_TABLES)} tablas × N nodos dinamicos")

print(f"\n🔍 Consultando nodos de parametrizacion por fabrica...")

# Contar nodos dinamicos por fabrica
dynamic_counts = {}
for factory in factories:
    factory_code = factory['code']
    factory_id = factory['id']
    total_dynamic = 0
    
    for param_table in PARAMETRIZATION_TABLES:
        dynamic_tags = get_parametrization_nodes_for_factory(param_table, factory_id)
        total_dynamic += len(dynamic_tags)
    
    dynamic_counts[factory_code] = total_dynamic
    print(f"  - {factory_code}: {total_dynamic} nodos dinamicos")

base_tags_count = len(BASE_TAGS)
total_tags = (base_tags_count * len(factories)) + sum(dynamic_counts.values())

print(f"\n📈 Total de tags a generar:")
print(f"  - Tags base: {base_tags_count} × {len(factories)} = {base_tags_count * len(factories)}")
print(f"  - Tags dinamicos: {sum(dynamic_counts.values())}")
print(f"  - TOTAL: {total_tags}")

print(f"\n📝 Generando archivos de configuracion...")

# Lista de archivos a generar (docker y railway usan el mismo config)
config_files = ["config.docker.yaml", "config.railway.yaml"]

for config_file in config_files:
    print(f"  - Generando {config_file}...")
    
    with open(config_file, "w") as file:
        file.write("# AUTO-GENERADO MULTI-FABRICA CON PARAMETRIZACION DINAMICA\n")
        file.write(f"# {len(factories)} fabricas\n")
        file.write(f"# - Tags regulares: {base_tags_count * len(factories)}\n")
        file.write(f"# - Tags dinamicos: {sum(dynamic_counts.values())}\n")
        file.write(f"# - TOTAL: {total_tags} tags\n\n")
        file.write("cache_ttl: 60\n")
        file.write("opcua_endpoint: opc.tcp://opcua-server:4840\n")
        file.write("opcua_timeout: 10\n")
        file.write("worker_pool: 8\n")
        file.write("read_interval: 2\n")
        file.write("tags:\n")
    
    for factory in factories:
        code = factory['code']
        factory_id = factory['id']
        
        file.write(f"\n# ===== FABRICA: {code.upper()} =====\n")
        file.write(f"# Tags regulares (6 tablas)\n")
        
        # 1. TAGS REGULARES (91 campos)
        for tag in BASE_TAGS:
            node_id = f"ns=2;s={code}.{tag['table']}.{tag['field']}"
            alias = f"{code.lower()}_{tag['table']}_{tag['field']}"
            file.write(f"- node_id: {node_id}\n")
            file.write(f"  ingenio: {code.lower()}\n")
            file.write(f"  proceso: {tag['proceso']}\n")
            file.write(f"  alias: {alias}\n")
            file.write(f"  unidad: {tag['unidad']}\n")
        
        # 2. TAGS DINAMICOS DE PARAMETRIZACION (9 tablas)
        file.write(f"\n# Tags parametrizacion (9 tablas dinamicas)\n")
        
        for param_table in PARAMETRIZATION_TABLES:
            dynamic_tags = get_parametrization_nodes_for_factory(param_table, factory_id)
            
            if dynamic_tags:
                file.write(f"# - {param_table}: {len(dynamic_tags)} nodos\n")
                
                for tag in dynamic_tags:
                    node_id = f"ns=2;s={code}.{param_table}.{tag['node_suffix']}"
                    alias = f"{code.lower()}_{param_table}_{tag['alias_suffix']}"
                    proceso = "parametrizacion"
                    
                    file.write(f"- node_id: {node_id}\n")
                    file.write(f"  ingenio: {code.lower()}\n")
                    file.write(f"  proceso: {proceso}\n")
                    file.write(f"  alias: {alias}\n")
                    file.write(f"  unidad: {tag['unidad']}\n")

print(f"\n✅ Archivos generados:")
print(f"   - config.docker.yaml: {total_tags} tags")
print(f"   - config.railway.yaml: {total_tags} tags")
print(f"   - {len(factories)} fabricas")
print("="*80)

