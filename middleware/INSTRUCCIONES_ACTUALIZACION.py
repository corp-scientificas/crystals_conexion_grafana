"""
============================================
ACTUALIZACIÓN DEL MIDDLEWARE PARA NUEVAS TABLAS
============================================

ARCHIVO: middleware/app.py

INSTRUCCIONES:
1. Agregar los nuevos mapeos al diccionario NODE_MAP existente
2. El middleware ya está preparado para manejar múltiples tablas
3. Solo necesitas EXTENDER el NODE_MAP con las 9 nuevas tablas

============================================
PASO 1: AGREGAR AL NODE_MAP (Línea ~40-150)
============================================

Busca la sección donde está definido NODE_MAP y agrega estas entradas:
"""

# ============================================
# AGREGAR ESTAS ENTRADAS AL NODE_MAP EXISTENTE
# ============================================

NUEVAS_ENTRADAS_NODE_MAP = """
    # ===== NUEVAS TABLAS - CRYSTALS PARAMETRIZATION =====
    
    "crystals_data_parametrization": {
        "id": "ns=2;s=crystals_data_parametrization.id",
        "factory_id": "ns=2;s=crystals_data_parametrization.factory_id",
        "time": "ns=2;s=crystals_data_parametrization.time",
        "created_at": "ns=2;s=crystals_data_parametrization.created_at",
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
    },
    
    "crystals_data_parametrization_ma": {
        "id": "ns=2;s=crystals_data_parametrization_ma.id",
        "factory_id": "ns=2;s=crystals_data_parametrization_ma.factory_id",
        "time": "ns=2;s=crystals_data_parametrization_ma.time",
        "created_at": "ns=2;s=crystals_data_parametrization_ma.created_at",
        "ma_window": "ns=2;s=crystals_data_parametrization_ma.ma_window",
        "ma_mean_size": "ns=2;s=crystals_data_parametrization_ma.ma_mean_size",
        "ma_cv": "ns=2;s=crystals_data_parametrization_ma.ma_cv",
        "ma_pct_optimal": "ns=2;s=crystals_data_parametrization_ma.ma_pct_optimal",
        "ma_temperature": "ns=2;s=crystals_data_parametrization_ma.ma_temperature",
        "ma_supersaturation": "ns=2;s=crystals_data_parametrization_ma.ma_supersaturation",
        "ma_growth_rate": "ns=2;s=crystals_data_parametrization_ma.ma_growth_rate",
        "ma_agitation": "ns=2;s=crystals_data_parametrization_ma.ma_agitation"
    },
    
    "crystals_data_parametrization_cv": {
        "id": "ns=2;s=crystals_data_parametrization_cv.id",
        "factory_id": "ns=2;s=crystals_data_parametrization_cv.factory_id",
        "time": "ns=2;s=crystals_data_parametrization_cv.time",
        "created_at": "ns=2;s=crystals_data_parametrization_cv.created_at",
        "cv_target": "ns=2;s=crystals_data_parametrization_cv.cv_target",
        "cv_current": "ns=2;s=crystals_data_parametrization_cv.cv_current",
        "cv_min": "ns=2;s=crystals_data_parametrization_cv.cv_min",
        "cv_max": "ns=2;s=crystals_data_parametrization_cv.cv_max",
        "cv_deviation": "ns=2;s=crystals_data_parametrization_cv.cv_deviation",
        "cv_trend": "ns=2;s=crystals_data_parametrization_cv.cv_trend",
        "cv_stability_index": "ns=2;s=crystals_data_parametrization_cv.cv_stability_index",
        "quality_score": "ns=2;s=crystals_data_parametrization_cv.quality_score"
    },
    
    "crystals_data_parametrization_nw_params": {
        "id": "ns=2;s=crystals_data_parametrization_nw_params.id",
        "factory_id": "ns=2;s=crystals_data_parametrization_nw_params.factory_id",
        "time": "ns=2;s=crystals_data_parametrization_nw_params.time",
        "created_at": "ns=2;s=crystals_data_parametrization_nw_params.created_at",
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
    },
    
    # ===== NUEVAS TABLAS - LABORATORY PARAMETRIZATION =====
    
    "laboratory_parametrization": {
        "id": "ns=2;s=laboratory_parametrization.id",
        "factory_id": "ns=2;s=laboratory_parametrization.factory_id",
        "time": "ns=2;s=laboratory_parametrization.time",
        "created_at": "ns=2;s=laboratory_parametrization.created_at",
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
    },
    
    "laboratory_calculated_refino_parametrization": {
        "id": "ns=2;s=laboratory_calculated_refino_parametrization.id",
        "factory_id": "ns=2;s=laboratory_calculated_refino_parametrization.factory_id",
        "time": "ns=2;s=laboratory_calculated_refino_parametrization.time",
        "created_at": "ns=2;s=laboratory_calculated_refino_parametrization.created_at",
        "refino_efficiency": "ns=2;s=laboratory_calculated_refino_parametrization.refino_efficiency",
        "refino_yield": "ns=2;s=laboratory_calculated_refino_parametrization.refino_yield",
        "refino_purity": "ns=2;s=laboratory_calculated_refino_parametrization.refino_purity",
        "refino_loss": "ns=2;s=laboratory_calculated_refino_parametrization.refino_loss",
        "refino_recovery": "ns=2;s=laboratory_calculated_refino_parametrization.refino_recovery",
        "refino_quality_index": "ns=2;s=laboratory_calculated_refino_parametrization.refino_quality_index",
        "refino_cost_per_ton": "ns=2;s=laboratory_calculated_refino_parametrization.refino_cost_per_ton",
        "refino_throughput": "ns=2;s=laboratory_calculated_refino_parametrization.refino_throughput"
    },
    
    "laboratory_calculated_masa_a_parametrization": {
        "id": "ns=2;s=laboratory_calculated_masa_a_parametrization.id",
        "factory_id": "ns=2;s=laboratory_calculated_masa_a_parametrization.factory_id",
        "time": "ns=2;s=laboratory_calculated_masa_a_parametrization.time",
        "created_at": "ns=2;s=laboratory_calculated_masa_a_parametrization.created_at",
        "masa_a_purity": "ns=2;s=laboratory_calculated_masa_a_parametrization.masa_a_purity",
        "masa_a_brix": "ns=2;s=laboratory_calculated_masa_a_parametrization.masa_a_brix",
        "masa_a_pol": "ns=2;s=laboratory_calculated_masa_a_parametrization.masa_a_pol",
        "masa_a_yield": "ns=2;s=laboratory_calculated_masa_a_parametrization.masa_a_yield",
        "masa_a_crystal_content": "ns=2;s=laboratory_calculated_masa_a_parametrization.masa_a_crystal_content",
        "masa_a_mother_liquor": "ns=2;s=laboratory_calculated_masa_a_parametrization.masa_a_mother_liquor",
        "masa_a_exhaustion": "ns=2;s=laboratory_calculated_masa_a_parametrization.masa_a_exhaustion",
        "masa_a_efficiency": "ns=2;s=laboratory_calculated_masa_a_parametrization.masa_a_efficiency"
    },
    
    "laboratory_calculated_masa_b_parametrization": {
        "id": "ns=2;s=laboratory_calculated_masa_b_parametrization.id",
        "factory_id": "ns=2;s=laboratory_calculated_masa_b_parametrization.factory_id",
        "time": "ns=2;s=laboratory_calculated_masa_b_parametrization.time",
        "created_at": "ns=2;s=laboratory_calculated_masa_b_parametrization.created_at",
        "masa_b_purity": "ns=2;s=laboratory_calculated_masa_b_parametrization.masa_b_purity",
        "masa_b_brix": "ns=2;s=laboratory_calculated_masa_b_parametrization.masa_b_brix",
        "masa_b_pol": "ns=2;s=laboratory_calculated_masa_b_parametrization.masa_b_pol",
        "masa_b_yield": "ns=2;s=laboratory_calculated_masa_b_parametrization.masa_b_yield",
        "masa_b_crystal_content": "ns=2;s=laboratory_calculated_masa_b_parametrization.masa_b_crystal_content",
        "masa_b_mother_liquor": "ns=2;s=laboratory_calculated_masa_b_parametrization.masa_b_mother_liquor",
        "masa_b_exhaustion": "ns=2;s=laboratory_calculated_masa_b_parametrization.masa_b_exhaustion",
        "masa_b_efficiency": "ns=2;s=laboratory_calculated_masa_b_parametrization.masa_b_efficiency"
    },
    
    "laboratory_calculated_masa_c_parametrization": {
        "id": "ns=2;s=laboratory_calculated_masa_c_parametrization.id",
        "factory_id": "ns=2;s=laboratory_calculated_masa_c_parametrization.factory_id",
        "time": "ns=2;s=laboratory_calculated_masa_c_parametrization.time",
        "created_at": "ns=2;s=laboratory_calculated_masa_c_parametrization.created_at",
        "masa_c_purity": "ns=2;s=laboratory_calculated_masa_c_parametrization.masa_c_purity",
        "masa_c_brix": "ns=2;s=laboratory_calculated_masa_c_parametrization.masa_c_brix",
        "masa_c_pol": "ns=2;s=laboratory_calculated_masa_c_parametrization.masa_c_pol",
        "masa_c_yield": "ns=2;s=laboratory_calculated_masa_c_parametrization.masa_c_yield",
        "masa_c_crystal_content": "ns=2;s=laboratory_calculated_masa_c_parametrization.masa_c_crystal_content",
        "masa_c_mother_liquor": "ns=2;s=laboratory_calculated_masa_c_parametrization.masa_c_mother_liquor",
        "masa_c_exhaustion": "ns=2;s=laboratory_calculated_masa_c_parametrization.masa_c_exhaustion",
        "masa_c_efficiency": "ns=2;s=laboratory_calculated_masa_c_parametrization.masa_c_efficiency"
    }
"""

print("""
============================================
INSTRUCCIONES DE INTEGRACIÓN - MIDDLEWARE
============================================

UBICACIÓN: middleware/app.py

1. Busca el diccionario NODE_MAP (aproximadamente línea 40-150)

2. Justo ANTES del cierre del diccionario NODE_MAP (antes de la llave de cierre '}'), 
   agrega UNA COMA después de la última entrada existente

3. Copia y pega las nuevas entradas mostradas arriba

4. IMPORTANTE: El middleware ya está diseñado para trabajar con múltiples tablas.
   La función build_factory_node_maps() automáticamente:
   - Detecta todas las tablas en NODE_MAP
   - Crea nodos prefijados por código de fábrica
   - Maneja el routing de eventos por factory_id

5. NO necesitas modificar:
   - La función process_table_event() (ya maneja particiones dinámicamente)
   - La función build_factory_node_maps() (ya procesa todo el NODE_MAP)
   - El loop principal (ya escucha el canal crystals_results)

6. VERIFICACIÓN:
   - Verifica que no haya comas duplicadas o faltantes
   - Verifica que todos los node_ids sigan el patrón: ns=2;s=tabla.campo
   - Verifica que los nombres de campos coincidan con tu esquema de BD

============================================
RESUMEN DE CAMBIOS
============================================

✅ SOLO NECESITAS EDITAR: NODE_MAP (agregar las 9 tablas nuevas)
✅ EL RESTO DEL CÓDIGO: Ya está preparado para multi-tabla y multi-fábrica
✅ TOTAL DE NODOS NUEVOS: ~95 nodos × número de fábricas

Ejemplo de cómo se verá el NODE_MAP después:

NODE_MAP = {
    # ... tablas existentes ...
    "analysis_results": { ... },
    
    # NUEVAS TABLAS
    "crystals_data_parametrization": { ... },
    "crystals_data_parametrization_ma": { ... },
    # ... etc
}

============================================
""")

# Imprimir el código listo para copiar
print("="*70)
print("CÓDIGO LISTO PARA COPIAR AL NODE_MAP:")
print("="*70)
print(NUEVAS_ENTRADAS_NODE_MAP)
print("="*70)
