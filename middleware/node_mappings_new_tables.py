"""
============================================
MAPEO DE NODOS OPC UA PARA NUEVAS TABLAS
============================================

Este archivo contiene las definiciones de mapeo para las 9 nuevas tablas.
Debe ser agregado al NODE_MAP existente en middleware/app.py

IMPORTANTE: Las estructuras de campos deben ajustarse según el esquema
real de las tablas en la base de datos. Los campos aquí son ejemplos
comunes basados en patrones típicos de parametrización.
"""

# ============================================
# GRUPO CRYSTALS PARAMETRIZATION (4 TABLAS)
# ============================================

CRYSTALS_DATA_PARAMETRIZATION_MAP = {
    "id": "ns=2;s=crystals_data_parametrization.id",
    "factory_id": "ns=2;s=crystals_data_parametrization.factory_id",
    "time": "ns=2;s=crystals_data_parametrization.time",
    "created_at": "ns=2;s=crystals_data_parametrization.created_at",
    "updated_at": "ns=2;s=crystals_data_parametrization.updated_at",
    # Parámetros de cristalización
    "target_size": "ns=2;s=crystals_data_parametrization.target_size",
    "min_size": "ns=2;s=crystals_data_parametrization.min_size",
    "max_size": "ns=2;s=crystals_data_parametrization.max_size",
    "target_cv": "ns=2;s=crystals_data_parametrization.target_cv",
    "temperature": "ns=2;s=crystals_data_parametrization.temperature",
    "supersaturation": "ns=2;s=crystals_data_parametrization.supersaturation",
    "growth_rate": "ns=2;s=crystals_data_parametrization.growth_rate",
    "nucleation_rate": "ns=2;s=crystals_data_parametrization.nucleation_rate",
    "agitation_speed": "ns=2;s=crystals_data_parametrization.agitation_speed",
    "residence_time": "ns=2;s=crystals_data_parametrization.residence_time"
}

CRYSTALS_DATA_PARAMETRIZATION_MA_MAP = {
    "id": "ns=2;s=crystals_data_parametrization_ma.id",
    "factory_id": "ns=2;s=crystals_data_parametrization_ma.factory_id",
    "time": "ns=2;s=crystals_data_parametrization_ma.time",
    "created_at": "ns=2;s=crystals_data_parametrization_ma.created_at",
    # Parámetros de Media Móvil (Moving Average)
    "ma_window": "ns=2;s=crystals_data_parametrization_ma.ma_window",
    "ma_mean_size": "ns=2;s=crystals_data_parametrization_ma.ma_mean_size",
    "ma_cv": "ns=2;s=crystals_data_parametrization_ma.ma_cv",
    "ma_pct_optimal": "ns=2;s=crystals_data_parametrization_ma.ma_pct_optimal",
    "ma_temperature": "ns=2;s=crystals_data_parametrization_ma.ma_temperature",
    "ma_supersaturation": "ns=2;s=crystals_data_parametrization_ma.ma_supersaturation",
    "ma_growth_rate": "ns=2;s=crystals_data_parametrization_ma.ma_growth_rate",
    "ma_agitation": "ns=2;s=crystals_data_parametrization_ma.ma_agitation"
}

CRYSTALS_DATA_PARAMETRIZATION_CV_MAP = {
    "id": "ns=2;s=crystals_data_parametrization_cv.id",
    "factory_id": "ns=2;s=crystals_data_parametrization_cv.factory_id",
    "time": "ns=2;s=crystals_data_parametrization_cv.time",
    "created_at": "ns=2;s=crystals_data_parametrization_cv.created_at",
    # Parámetros de Coeficiente de Variación
    "cv_target": "ns=2;s=crystals_data_parametrization_cv.cv_target",
    "cv_current": "ns=2;s=crystals_data_parametrization_cv.cv_current",
    "cv_min": "ns=2;s=crystals_data_parametrization_cv.cv_min",
    "cv_max": "ns=2;s=crystals_data_parametrization_cv.cv_max",
    "cv_deviation": "ns=2;s=crystals_data_parametrization_cv.cv_deviation",
    "cv_trend": "ns=2;s=crystals_data_parametrization_cv.cv_trend",
    "cv_stability_index": "ns=2;s=crystals_data_parametrization_cv.cv_stability_index",
    "quality_score": "ns=2;s=crystals_data_parametrization_cv.quality_score"
}

CRYSTALS_DATA_PARAMETRIZATION_NW_PARAMS_MAP = {
    "id": "ns=2;s=crystals_data_parametrization_nw_params.id",
    "factory_id": "ns=2;s=crystals_data_parametrization_nw_params.factory_id",
    "time": "ns=2;s=crystals_data_parametrization_nw_params.time",
    "created_at": "ns=2;s=crystals_data_parametrization_nw_params.created_at",
    # Parámetros de Red Neuronal / Neural Network
    "nw_input_layer": "ns=2;s=crystals_data_parametrization_nw_params.nw_input_layer",
    "nw_hidden_layers": "ns=2;s=crystals_data_parametrization_nw_params.nw_hidden_layers",
    "nw_output_layer": "ns=2;s=crystals_data_parametrization_nw_params.nw_output_layer",
    "nw_learning_rate": "ns=2;s=crystals_data_parametrization_nw_params.nw_learning_rate",
    "nw_epochs": "ns=2;s=crystals_data_parametrization_nw_params.nw_epochs",
    "nw_batch_size": "ns=2;s=crystals_data_parametrization_nw_params.nw_batch_size",
    "nw_accuracy": "ns=2;s=crystals_data_parametrization_nw_params.nw_accuracy",
    "nw_loss": "ns=2;s=crystals_data_parametrization_nw_params.nw_loss",
    "nw_prediction": "ns=2;s=crystals_data_parametrization_nw_params.nw_prediction",
    "nw_confidence": "ns=2;s=crystals_data_parametrization_nw_params.nw_confidence"
}

# ============================================
# GRUPO LABORATORY PARAMETRIZATION (5 TABLAS)
# ============================================

LABORATORY_PARAMETRIZATION_MAP = {
    "id": "ns=2;s=laboratory_parametrization.id",
    "factory_id": "ns=2;s=laboratory_parametrization.factory_id",
    "time": "ns=2;s=laboratory_parametrization.time",
    "created_at": "ns=2;s=laboratory_parametrization.created_at",
    # Parámetros generales de laboratorio
    "sample_id": "ns=2;s=laboratory_parametrization.sample_id",
    "batch_number": "ns=2;s=laboratory_parametrization.batch_number",
    "operator": "ns=2;s=laboratory_parametrization.operator",
    "temperature": "ns=2;s=laboratory_parametrization.temperature",
    "ph_level": "ns=2;s=laboratory_parametrization.ph_level",
    "density": "ns=2;s=laboratory_parametrization.density",
    "viscosity": "ns=2;s=laboratory_parametrization.viscosity",
    "color_index": "ns=2;s=laboratory_parametrization.color_index",
    "turbidity": "ns=2;s=laboratory_parametrization.turbidity",
    "conductivity": "ns=2;s=laboratory_parametrization.conductivity"
}

LABORATORY_CALCULATED_REFINO_PARAMETRIZATION_MAP = {
    "id": "ns=2;s=laboratory_calculated_refino_parametrization.id",
    "factory_id": "ns=2;s=laboratory_calculated_refino_parametrization.factory_id",
    "time": "ns=2;s=laboratory_calculated_refino_parametrization.time",
    "created_at": "ns=2;s=laboratory_calculated_refino_parametrization.created_at",
    # Parámetros calculados de refino
    "refino_efficiency": "ns=2;s=laboratory_calculated_refino_parametrization.refino_efficiency",
    "refino_yield": "ns=2;s=laboratory_calculated_refino_parametrization.refino_yield",
    "refino_purity": "ns=2;s=laboratory_calculated_refino_parametrization.refino_purity",
    "refino_loss": "ns=2;s=laboratory_calculated_refino_parametrization.refino_loss",
    "refino_recovery": "ns=2;s=laboratory_calculated_refino_parametrization.refino_recovery",
    "refino_quality_index": "ns=2;s=laboratory_calculated_refino_parametrization.refino_quality_index",
    "refino_cost_per_ton": "ns=2;s=laboratory_calculated_refino_parametrization.refino_cost_per_ton",
    "refino_throughput": "ns=2;s=laboratory_calculated_refino_parametrization.refino_throughput"
}

LABORATORY_CALCULATED_MASA_A_PARAMETRIZATION_MAP = {
    "id": "ns=2;s=laboratory_calculated_masa_a_parametrization.id",
    "factory_id": "ns=2;s=laboratory_calculated_masa_a_parametrization.factory_id",
    "time": "ns=2;s=laboratory_calculated_masa_a_parametrization.time",
    "created_at": "ns=2;s=laboratory_calculated_masa_a_parametrization.created_at",
    # Parámetros calculados de Masa A
    "masa_a_purity": "ns=2;s=laboratory_calculated_masa_a_parametrization.masa_a_purity",
    "masa_a_brix": "ns=2;s=laboratory_calculated_masa_a_parametrization.masa_a_brix",
    "masa_a_pol": "ns=2;s=laboratory_calculated_masa_a_parametrization.masa_a_pol",
    "masa_a_yield": "ns=2;s=laboratory_calculated_masa_a_parametrization.masa_a_yield",
    "masa_a_crystal_content": "ns=2;s=laboratory_calculated_masa_a_parametrization.masa_a_crystal_content",
    "masa_a_mother_liquor": "ns=2;s=laboratory_calculated_masa_a_parametrization.masa_a_mother_liquor",
    "masa_a_exhaustion": "ns=2;s=laboratory_calculated_masa_a_parametrization.masa_a_exhaustion",
    "masa_a_efficiency": "ns=2;s=laboratory_calculated_masa_a_parametrization.masa_a_efficiency"
}

LABORATORY_CALCULATED_MASA_B_PARAMETRIZATION_MAP = {
    "id": "ns=2;s=laboratory_calculated_masa_b_parametrization.id",
    "factory_id": "ns=2;s=laboratory_calculated_masa_b_parametrization.factory_id",
    "time": "ns=2;s=laboratory_calculated_masa_b_parametrization.time",
    "created_at": "ns=2;s=laboratory_calculated_masa_b_parametrization.created_at",
    # Parámetros calculados de Masa B
    "masa_b_purity": "ns=2;s=laboratory_calculated_masa_b_parametrization.masa_b_purity",
    "masa_b_brix": "ns=2;s=laboratory_calculated_masa_b_parametrization.masa_b_brix",
    "masa_b_pol": "ns=2;s=laboratory_calculated_masa_b_parametrization.masa_b_pol",
    "masa_b_yield": "ns=2;s=laboratory_calculated_masa_b_parametrization.masa_b_yield",
    "masa_b_crystal_content": "ns=2;s=laboratory_calculated_masa_b_parametrization.masa_b_crystal_content",
    "masa_b_mother_liquor": "ns=2;s=laboratory_calculated_masa_b_parametrization.masa_b_mother_liquor",
    "masa_b_exhaustion": "ns=2;s=laboratory_calculated_masa_b_parametrization.masa_b_exhaustion",
    "masa_b_efficiency": "ns=2;s=laboratory_calculated_masa_b_parametrization.masa_b_efficiency"
}

LABORATORY_CALCULATED_MASA_C_PARAMETRIZATION_MAP = {
    "id": "ns=2;s=laboratory_calculated_masa_c_parametrization.id",
    "factory_id": "ns=2;s=laboratory_calculated_masa_c_parametrization.factory_id",
    "time": "ns=2;s=laboratory_calculated_masa_c_parametrization.time",
    "created_at": "ns=2;s=laboratory_calculated_masa_c_parametrization.created_at",
    # Parámetros calculados de Masa C
    "masa_c_purity": "ns=2;s=laboratory_calculated_masa_c_parametrization.masa_c_purity",
    "masa_c_brix": "ns=2;s=laboratory_calculated_masa_c_parametrization.masa_c_brix",
    "masa_c_pol": "ns=2;s=laboratory_calculated_masa_c_parametrization.masa_c_pol",
    "masa_c_yield": "ns=2;s=laboratory_calculated_masa_c_parametrization.masa_c_yield",
    "masa_c_crystal_content": "ns=2;s=laboratory_calculated_masa_c_parametrization.masa_c_crystal_content",
    "masa_c_mother_liquor": "ns=2;s=laboratory_calculated_masa_c_parametrization.masa_c_mother_liquor",
    "masa_c_exhaustion": "ns=2;s=laboratory_calculated_masa_c_parametrization.masa_c_exhaustion",
    "masa_c_efficiency": "ns=2;s=laboratory_calculated_masa_c_parametrization.masa_c_efficiency"
}

# ============================================
# EXPORTAR MAPEOS COMBINADOS
# ============================================

NEW_TABLES_NODE_MAP = {
    "crystals_data_parametrization": CRYSTALS_DATA_PARAMETRIZATION_MAP,
    "crystals_data_parametrization_ma": CRYSTALS_DATA_PARAMETRIZATION_MA_MAP,
    "crystals_data_parametrization_cv": CRYSTALS_DATA_PARAMETRIZATION_CV_MAP,
    "crystals_data_parametrization_nw_params": CRYSTALS_DATA_PARAMETRIZATION_NW_PARAMS_MAP,
    "laboratory_parametrization": LABORATORY_PARAMETRIZATION_MAP,
    "laboratory_calculated_refino_parametrization": LABORATORY_CALCULATED_REFINO_PARAMETRIZATION_MAP,
    "laboratory_calculated_masa_a_parametrization": LABORATORY_CALCULATED_MASA_A_PARAMETRIZATION_MAP,
    "laboratory_calculated_masa_b_parametrization": LABORATORY_CALCULATED_MASA_B_PARAMETRIZATION_MAP,
    "laboratory_calculated_masa_c_parametrization": LABORATORY_CALCULATED_MASA_C_PARAMETRIZATION_MAP
}

# Contar nodos totales
TOTAL_NEW_NODES = sum(len(mapping) for mapping in NEW_TABLES_NODE_MAP.values())

print(f"""
============================================
RESUMEN DE NUEVOS NODOS OPC UA
============================================
Total de tablas nuevas: {len(NEW_TABLES_NODE_MAP)}
Total de nodos nuevos: {TOTAL_NEW_NODES}

Distribución por tabla:
""")

for table_name, mapping in NEW_TABLES_NODE_MAP.items():
    print(f"  - {table_name}: {len(mapping)} nodos")

print("============================================")
