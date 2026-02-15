-- ============================================
-- FUNCIÓN DE TRIGGER PARA NOTIFICACIONES
-- ============================================
-- Esta función debe existir previamente en la base de datos
-- Si no existe, ejecutar primero:
/*
CREATE OR REPLACE FUNCTION notify_table_change()
RETURNS TRIGGER AS $$
DECLARE
    payload JSON;
BEGIN
    -- Construir payload JSON con nombre de tabla y datos
    payload = json_build_object(
        'tabla', TG_TABLE_NAME,
        'operacion', TG_OP,
        'valores', row_to_json(NEW)
    );
    
    -- Enviar notificación al canal 'crystals_results'
    PERFORM pg_notify('crystals_results', payload::text);
    
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;
*/

-- ============================================
-- TRIGGERS PARA NUEVAS TABLAS - PARTICIÓN P3
-- ============================================

-- GRUPO CRYSTALS PARAMETRIZATION (4 tablas)
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_p3 ON crystals_data_parametrization_p3;
CREATE TRIGGER notify_crystals_data_parametrization_p3 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_ma_p3 ON crystals_data_parametrization_ma_p3;
CREATE TRIGGER notify_crystals_data_parametrization_ma_p3 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_ma_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_cv_p3 ON crystals_data_parametrization_cv_p3;
CREATE TRIGGER notify_crystals_data_parametrization_cv_p3 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_cv_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_nw_params_p3 ON crystals_data_parametrization_nw_params_p3;
CREATE TRIGGER notify_crystals_data_parametrization_nw_params_p3 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_nw_params_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- GRUPO LABORATORY PARAMETRIZATION (5 tablas)
DROP TRIGGER IF EXISTS notify_laboratory_parametrization_p3 ON laboratory_parametrization_p3;
CREATE TRIGGER notify_laboratory_parametrization_p3 
AFTER INSERT OR UPDATE ON laboratory_parametrization_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_laboratory_calculated_refino_parametrization_p3 ON laboratory_calculated_refino_parametrization_p3;
CREATE TRIGGER notify_laboratory_calculated_refino_parametrization_p3 
AFTER INSERT OR UPDATE ON laboratory_calculated_refino_parametrization_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_a_parametrization_p3 ON laboratory_calculated_masa_a_parametrization_p3;
CREATE TRIGGER notify_laboratory_calculated_masa_a_parametrization_p3 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_a_parametrization_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_b_parametrization_p3 ON laboratory_calculated_masa_b_parametrization_p3;
CREATE TRIGGER notify_laboratory_calculated_masa_b_parametrization_p3 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_b_parametrization_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_c_parametrization_p3 ON laboratory_calculated_masa_c_parametrization_p3;
CREATE TRIGGER notify_laboratory_calculated_masa_c_parametrization_p3 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_c_parametrization_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();


-- ============================================
-- TRIGGERS PARA NUEVAS TABLAS - PARTICIÓN P4
-- ============================================

-- GRUPO CRYSTALS PARAMETRIZATION (4 tablas)
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_p4 ON crystals_data_parametrization_p4;
CREATE TRIGGER notify_crystals_data_parametrization_p4 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_ma_p4 ON crystals_data_parametrization_ma_p4;
CREATE TRIGGER notify_crystals_data_parametrization_ma_p4 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_ma_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_cv_p4 ON crystals_data_parametrization_cv_p4;
CREATE TRIGGER notify_crystals_data_parametrization_cv_p4 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_cv_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_nw_params_p4 ON crystals_data_parametrization_nw_params_p4;
CREATE TRIGGER notify_crystals_data_parametrization_nw_params_p4 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_nw_params_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- GRUPO LABORATORY PARAMETRIZATION (5 tablas)
DROP TRIGGER IF EXISTS notify_laboratory_parametrization_p4 ON laboratory_parametrization_p4;
CREATE TRIGGER notify_laboratory_parametrization_p4 
AFTER INSERT OR UPDATE ON laboratory_parametrization_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_laboratory_calculated_refino_parametrization_p4 ON laboratory_calculated_refino_parametrization_p4;
CREATE TRIGGER notify_laboratory_calculated_refino_parametrization_p4 
AFTER INSERT OR UPDATE ON laboratory_calculated_refino_parametrization_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_a_parametrization_p4 ON laboratory_calculated_masa_a_parametrization_p4;
CREATE TRIGGER notify_laboratory_calculated_masa_a_parametrization_p4 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_a_parametrization_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_b_parametrization_p4 ON laboratory_calculated_masa_b_parametrization_p4;
CREATE TRIGGER notify_laboratory_calculated_masa_b_parametrization_p4 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_b_parametrization_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_c_parametrization_p4 ON laboratory_calculated_masa_c_parametrization_p4;
CREATE TRIGGER notify_laboratory_calculated_masa_c_parametrization_p4 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_c_parametrization_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();


-- ============================================
-- TRIGGERS PARA NUEVAS TABLAS - PARTICIÓN P5
-- ============================================

-- GRUPO CRYSTALS PARAMETRIZATION (4 tablas)
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_p5 ON crystals_data_parametrization_p5;
CREATE TRIGGER notify_crystals_data_parametrization_p5 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_ma_p5 ON crystals_data_parametrization_ma_p5;
CREATE TRIGGER notify_crystals_data_parametrization_ma_p5 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_ma_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_cv_p5 ON crystals_data_parametrization_cv_p5;
CREATE TRIGGER notify_crystals_data_parametrization_cv_p5 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_cv_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_nw_params_p5 ON crystals_data_parametrization_nw_params_p5;
CREATE TRIGGER notify_crystals_data_parametrization_nw_params_p5 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_nw_params_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- GRUPO LABORATORY PARAMETRIZATION (5 tablas)
DROP TRIGGER IF EXISTS notify_laboratory_parametrization_p5 ON laboratory_parametrization_p5;
CREATE TRIGGER notify_laboratory_parametrization_p5 
AFTER INSERT OR UPDATE ON laboratory_parametrization_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_laboratory_calculated_refino_parametrization_p5 ON laboratory_calculated_refino_parametrization_p5;
CREATE TRIGGER notify_laboratory_calculated_refino_parametrization_p5 
AFTER INSERT OR UPDATE ON laboratory_calculated_refino_parametrization_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_a_parametrization_p5 ON laboratory_calculated_masa_a_parametrization_p5;
CREATE TRIGGER notify_laboratory_calculated_masa_a_parametrization_p5 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_a_parametrization_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_b_parametrization_p5 ON laboratory_calculated_masa_b_parametrization_p5;
CREATE TRIGGER notify_laboratory_calculated_masa_b_parametrization_p5 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_b_parametrization_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_c_parametrization_p5 ON laboratory_calculated_masa_c_parametrization_p5;
CREATE TRIGGER notify_laboratory_calculated_masa_c_parametrization_p5 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_c_parametrization_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- ============================================
-- RESUMEN DE TRIGGERS CREADOS
-- ============================================
-- Total de triggers creados: 27 (9 tablas × 3 particiones)
-- 
-- Particiones: p3, p4, p5
-- 
-- Tablas nuevas:
-- 1. crystals_data_parametrization
-- 2. crystals_data_parametrization_ma
-- 3. crystals_data_parametrization_cv
-- 4. crystals_data_parametrization_nw_params
-- 5. laboratory_parametrization
-- 6. laboratory_calculated_refino_parametrization
-- 7. laboratory_calculated_masa_a_parametrization
-- 8. laboratory_calculated_masa_b_parametrization
-- 9. laboratory_calculated_masa_c_parametrization
--
-- Canal de notificación: crystals_results
-- ============================================
