"""
============================================
ACTUALIZACIÓN DEL SERVER-OPCUA PARA NUEVAS TABLAS
============================================

ARCHIVO: server-opcua/server.py

INSTRUCCIONES:
1. Agregar las nuevas estructuras al diccionario NODE_STRUCTURE existente
2. El servidor ya está preparado para crear nodos por fábrica automáticamente
3. Solo necesitas EXTENDER NODE_STRUCTURE con las 9 nuevas tablas

============================================
PASO 1: AGREGAR AL NODE_STRUCTURE (Línea ~35-150)
============================================

Busca la sección donde está definido NODE_STRUCTURE y agrega estas entradas:
"""

from opcua import ua

# ============================================
# AGREGAR ESTAS ENTRADAS AL NODE_STRUCTURE EXISTENTE
# ============================================

NUEVAS_ENTRADAS_NODE_STRUCTURE = """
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
"""

print("""
============================================
INSTRUCCIONES DE INTEGRACIÓN - SERVER OPCUA
============================================

UBICACIÓN: server-opcua/server.py

1. Busca el diccionario NODE_STRUCTURE (aproximadamente línea 35-150)

2. Justo ANTES del cierre del diccionario NODE_STRUCTURE (antes de la llave de cierre '}'), 
   agrega UNA COMA después de la última entrada existente

3. Copia y pega las nuevas entradas mostradas arriba

4. IMPORTANTE: El servidor ya está diseñado para trabajar con múltiples tablas y fábricas.
   El bucle de creación de nodos automáticamente:
   - Itera sobre todas las tablas en NODE_STRUCTURE
   - Crea nodos para cada fábrica con prefijo CODE
   - Establece tipos de datos y valores iniciales
   - Hace los nodos escribibles (writable)

5. NO necesitas modificar:
   - El bucle de creación de nodos (líneas ~180-220)
   - La lógica de monitoreo de cambios
   - La estructura de namespaces

6. VERIFICACIÓN:
   - Verifica que no haya comas duplicadas o faltantes
   - Verifica que todos los tipos sean ua.VariantType válidos
   - Verifica que los valores iniciales correspondan al tipo
   - Verifica que los nombres de campos coincidan con tu esquema de BD

============================================
TIPOS DE DATOS DISPONIBLES
============================================

✅ ua.VariantType.Int64      → Enteros grandes (id, factory_id)
✅ ua.VariantType.Double     → Números decimales (temperaturas, porcentajes)
✅ ua.VariantType.Float      → Números decimales de menor precisión
✅ ua.VariantType.String     → Texto (time, batch_number, operator)
✅ ua.VariantType.Boolean    → Verdadero/Falso

============================================
RESUMEN DE CAMBIOS
============================================

✅ SOLO NECESITAS EDITAR: NODE_STRUCTURE (agregar las 9 tablas nuevas)
✅ EL RESTO DEL CÓDIGO: Ya está preparado para multi-tabla y multi-fábrica
✅ TOTAL DE NODOS NUEVOS: ~95 campos × número de fábricas

Ejemplo de cómo se verá NODE_STRUCTURE después:

NODE_STRUCTURE = {
    # ... tablas existentes ...
    "analysis_results": { ... },
    
    # NUEVAS TABLAS
    "crystals_data_parametrization": {
        "id": {"type": ua.VariantType.Int64, "initial": 0},
        "temperature": {"type": ua.VariantType.Double, "initial": 0.0},
        # ...
    },
    # ... etc
}

El servidor creará automáticamente nodos como:
- ALTA_crystals_data_parametrization (objeto)
  ├─ id (variable Int64)
  ├─ temperature (variable Double)
  └─ ... (resto de campos)

Y repetirá esto para cada fábrica en la base de datos.

============================================
""")

# Imprimir el código listo para copiar
print("="*70)
print("CÓDIGO LISTO PARA COPIAR AL NODE_STRUCTURE:")
print("="*70)
print(NUEVAS_ENTRADAS_NODE_STRUCTURE)
print("="*70)
