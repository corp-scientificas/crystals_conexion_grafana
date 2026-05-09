#!/usr/bin/env python3
import os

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
    {"table": "analysis_results", "field": "calibration_name", "proceso": "resultados_analisis", "unidad": "text"},
    {"table": "calibrations", "field": "id", "proceso": "calibraciones", "unidad": "count"},
    {"table": "calibrations", "field": "name", "proceso": "calibraciones", "unidad": "text"},
    {"table": "calibrations", "field": "active", "proceso": "calibraciones", "unidad": "boolean"},
    {"table": "calibrations", "field": "factory_id", "proceso": "calibraciones", "unidad": "count"},
]

factories = ["alta", "incauca", "laura", "andres", "sebastian"]

with open("/Users/andresyesidmottasarmiento/OneDrive/timescale-docker/exporter-go/config.railway.yaml", "w") as file:
    file.write("# AUTO-GENERADO MANUALMENTE\n")
    file.write("cache_ttl: 60\n")
    file.write("opcua_endpoint: opc.tcp://opcua-server:4840\n")
    file.write("opcua_timeout: 10\n")
    file.write("worker_pool: 8\n")
    file.write("read_interval: 2\n")
    file.write("tags:\n")
    
    for code in factories:
        file.write(f"\n# ===== FABRICA: {code} =====\n")
        for tag in BASE_TAGS:
            node_id = f"ns=2;s={code}.{tag['table']}.{tag['field']}"
            alias = f"{code.lower()}_{tag['table']}_{tag['field']}"
            file.write(f"- node_id: {node_id}\n")
            file.write(f"  ingenio: {code.lower()}\n")
            file.write(f"  proceso: {tag['proceso']}\n")
            file.write(f"  alias: {alias}\n")
            file.write(f"  unidad: {tag['unidad']}\n")

print("Generated config.railway.yaml")
