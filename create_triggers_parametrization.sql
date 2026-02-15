-- ================================================================
-- TRIGGERS PARA TABLAS DE PARAMETRIZACIÓN
-- ================================================================
-- Estas tablas usan el mismo notify_table_change() que las regulares
-- El middleware tiene lógica especial para manejar parametrización
-- ================================================================

-- ================================================================
-- PARTICIÓN p1 (alta - ID=1)
-- ================================================================

-- laboratory_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_parametrization_p1 ON laboratory_parametrization_p1;
CREATE TRIGGER notify_laboratory_parametrization_p1 
AFTER INSERT OR UPDATE ON laboratory_parametrization_p1 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_p1 ON crystals_data_parametrization_p1;
CREATE TRIGGER notify_crystals_data_parametrization_p1 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_p1 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization_ma
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_ma_p1 ON crystals_data_parametrization_ma_p1;
CREATE TRIGGER notify_crystals_data_parametrization_ma_p1 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_ma_p1 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization_cv
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_cv_p1 ON crystals_data_parametrization_cv_p1;
CREATE TRIGGER notify_crystals_data_parametrization_cv_p1 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_cv_p1 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization_nw_params
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_nw_params_p1 ON crystals_data_parametrization_nw_params_p1;
CREATE TRIGGER notify_crystals_data_parametrization_nw_params_p1 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_nw_params_p1 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_refino_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_refino_parametrization_p1 ON laboratory_calculated_refino_parametrization_p1;
CREATE TRIGGER notify_laboratory_calculated_refino_parametrization_p1 
AFTER INSERT OR UPDATE ON laboratory_calculated_refino_parametrization_p1 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_masa_a_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_a_parametrization_p1 ON laboratory_calculated_masa_a_parametrization_p1;
CREATE TRIGGER notify_laboratory_calculated_masa_a_parametrization_p1 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_a_parametrization_p1 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_masa_b_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_b_parametrization_p1 ON laboratory_calculated_masa_b_parametrization_p1;
CREATE TRIGGER notify_laboratory_calculated_masa_b_parametrization_p1 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_b_parametrization_p1 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_masa_c_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_c_parametrization_p1 ON laboratory_calculated_masa_c_parametrization_p1;
CREATE TRIGGER notify_laboratory_calculated_masa_c_parametrization_p1 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_c_parametrization_p1 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();


-- ================================================================
-- PARTICIÓN p2 (inca - ID=2)
-- ================================================================

-- laboratory_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_parametrization_p2 ON laboratory_parametrization_p2;
CREATE TRIGGER notify_laboratory_parametrization_p2 
AFTER INSERT OR UPDATE ON laboratory_parametrization_p2 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_p2 ON crystals_data_parametrization_p2;
CREATE TRIGGER notify_crystals_data_parametrization_p2 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_p2 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization_ma
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_ma_p2 ON crystals_data_parametrization_ma_p2;
CREATE TRIGGER notify_crystals_data_parametrization_ma_p2 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_ma_p2 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization_cv
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_cv_p2 ON crystals_data_parametrization_cv_p2;
CREATE TRIGGER notify_crystals_data_parametrization_cv_p2 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_cv_p2 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization_nw_params
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_nw_params_p2 ON crystals_data_parametrization_nw_params_p2;
CREATE TRIGGER notify_crystals_data_parametrization_nw_params_p2 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_nw_params_p2 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_refino_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_refino_parametrization_p2 ON laboratory_calculated_refino_parametrization_p2;
CREATE TRIGGER notify_laboratory_calculated_refino_parametrization_p2 
AFTER INSERT OR UPDATE ON laboratory_calculated_refino_parametrization_p2 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_masa_a_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_a_parametrization_p2 ON laboratory_calculated_masa_a_parametrization_p2;
CREATE TRIGGER notify_laboratory_calculated_masa_a_parametrization_p2 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_a_parametrization_p2 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_masa_b_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_b_parametrization_p2 ON laboratory_calculated_masa_b_parametrization_p2;
CREATE TRIGGER notify_laboratory_calculated_masa_b_parametrization_p2 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_b_parametrization_p2 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_masa_c_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_c_parametrization_p2 ON laboratory_calculated_masa_c_parametrization_p2;
CREATE TRIGGER notify_laboratory_calculated_masa_c_parametrization_p2 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_c_parametrization_p2 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();


-- ================================================================
-- PARTICIÓN p3 (laura - ID=3)
-- ================================================================

-- laboratory_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_parametrization_p3 ON laboratory_parametrization_p3;
CREATE TRIGGER notify_laboratory_parametrization_p3 
AFTER INSERT OR UPDATE ON laboratory_parametrization_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_p3 ON crystals_data_parametrization_p3;
CREATE TRIGGER notify_crystals_data_parametrization_p3 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization_ma
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_ma_p3 ON crystals_data_parametrization_ma_p3;
CREATE TRIGGER notify_crystals_data_parametrization_ma_p3 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_ma_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization_cv
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_cv_p3 ON crystals_data_parametrization_cv_p3;
CREATE TRIGGER notify_crystals_data_parametrization_cv_p3 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_cv_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization_nw_params
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_nw_params_p3 ON crystals_data_parametrization_nw_params_p3;
CREATE TRIGGER notify_crystals_data_parametrization_nw_params_p3 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_nw_params_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_refino_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_refino_parametrization_p3 ON laboratory_calculated_refino_parametrization_p3;
CREATE TRIGGER notify_laboratory_calculated_refino_parametrization_p3 
AFTER INSERT OR UPDATE ON laboratory_calculated_refino_parametrization_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_masa_a_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_a_parametrization_p3 ON laboratory_calculated_masa_a_parametrization_p3;
CREATE TRIGGER notify_laboratory_calculated_masa_a_parametrization_p3 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_a_parametrization_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_masa_b_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_b_parametrization_p3 ON laboratory_calculated_masa_b_parametrization_p3;
CREATE TRIGGER notify_laboratory_calculated_masa_b_parametrization_p3 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_b_parametrization_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_masa_c_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_c_parametrization_p3 ON laboratory_calculated_masa_c_parametrization_p3;
CREATE TRIGGER notify_laboratory_calculated_masa_c_parametrization_p3 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_c_parametrization_p3 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();


-- ================================================================
-- PARTICIÓN p4 (andres - ID=4)
-- ================================================================

-- laboratory_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_parametrization_p4 ON laboratory_parametrization_p4;
CREATE TRIGGER notify_laboratory_parametrization_p4 
AFTER INSERT OR UPDATE ON laboratory_parametrization_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_p4 ON crystals_data_parametrization_p4;
CREATE TRIGGER notify_crystals_data_parametrization_p4 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization_ma
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_ma_p4 ON crystals_data_parametrization_ma_p4;
CREATE TRIGGER notify_crystals_data_parametrization_ma_p4 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_ma_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization_cv
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_cv_p4 ON crystals_data_parametrization_cv_p4;
CREATE TRIGGER notify_crystals_data_parametrization_cv_p4 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_cv_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization_nw_params
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_nw_params_p4 ON crystals_data_parametrization_nw_params_p4;
CREATE TRIGGER notify_crystals_data_parametrization_nw_params_p4 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_nw_params_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_refino_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_refino_parametrization_p4 ON laboratory_calculated_refino_parametrization_p4;
CREATE TRIGGER notify_laboratory_calculated_refino_parametrization_p4 
AFTER INSERT OR UPDATE ON laboratory_calculated_refino_parametrization_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_masa_a_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_a_parametrization_p4 ON laboratory_calculated_masa_a_parametrization_p4;
CREATE TRIGGER notify_laboratory_calculated_masa_a_parametrization_p4 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_a_parametrization_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_masa_b_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_b_parametrization_p4 ON laboratory_calculated_masa_b_parametrization_p4;
CREATE TRIGGER notify_laboratory_calculated_masa_b_parametrization_p4 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_b_parametrization_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_masa_c_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_c_parametrization_p4 ON laboratory_calculated_masa_c_parametrization_p4;
CREATE TRIGGER notify_laboratory_calculated_masa_c_parametrization_p4 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_c_parametrization_p4 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();


-- ================================================================
-- PARTICIÓN p5 (sebastian - ID=5)
-- ================================================================

-- laboratory_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_parametrization_p5 ON laboratory_parametrization_p5;
CREATE TRIGGER notify_laboratory_parametrization_p5 
AFTER INSERT OR UPDATE ON laboratory_parametrization_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_p5 ON crystals_data_parametrization_p5;
CREATE TRIGGER notify_crystals_data_parametrization_p5 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization_ma
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_ma_p5 ON crystals_data_parametrization_ma_p5;
CREATE TRIGGER notify_crystals_data_parametrization_ma_p5 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_ma_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization_cv
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_cv_p5 ON crystals_data_parametrization_cv_p5;
CREATE TRIGGER notify_crystals_data_parametrization_cv_p5 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_cv_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- crystals_data_parametrization_nw_params
DROP TRIGGER IF EXISTS notify_crystals_data_parametrization_nw_params_p5 ON crystals_data_parametrization_nw_params_p5;
CREATE TRIGGER notify_crystals_data_parametrization_nw_params_p5 
AFTER INSERT OR UPDATE ON crystals_data_parametrization_nw_params_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_refino_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_refino_parametrization_p5 ON laboratory_calculated_refino_parametrization_p5;
CREATE TRIGGER notify_laboratory_calculated_refino_parametrization_p5 
AFTER INSERT OR UPDATE ON laboratory_calculated_refino_parametrization_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_masa_a_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_a_parametrization_p5 ON laboratory_calculated_masa_a_parametrization_p5;
CREATE TRIGGER notify_laboratory_calculated_masa_a_parametrization_p5 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_a_parametrization_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_masa_b_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_b_parametrization_p5 ON laboratory_calculated_masa_b_parametrization_p5;
CREATE TRIGGER notify_laboratory_calculated_masa_b_parametrization_p5 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_b_parametrization_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();

-- laboratory_calculated_masa_c_parametrization
DROP TRIGGER IF EXISTS notify_laboratory_calculated_masa_c_parametrization_p5 ON laboratory_calculated_masa_c_parametrization_p5;
CREATE TRIGGER notify_laboratory_calculated_masa_c_parametrization_p5 
AFTER INSERT OR UPDATE ON laboratory_calculated_masa_c_parametrization_p5 
FOR EACH ROW EXECUTE FUNCTION notify_table_change();


-- ================================================================
-- RESUMEN
-- ================================================================
-- Total de triggers creados: 45 (9 tablas × 5 particiones)
-- 
-- LISTA DE TABLAS DE PARAMETRIZACIÓN:
-- 1. laboratory_parametrization (ESPECIAL: usa 'material' en vez de 'parameter')
-- 2. crystals_data_parametrization
-- 3. crystals_data_parametrization_ma
-- 4. crystals_data_parametrization_cv
-- 5. crystals_data_parametrization_nw_params
-- 6. laboratory_calculated_refino_parametrization
-- 7. laboratory_calculated_masa_a_parametrization
-- 8. laboratory_calculated_masa_b_parametrization
-- 9. laboratory_calculated_masa_c_parametrization
--
-- NOTAS:
-- - Todos usan la función notify_table_change() existente
-- - El middleware tiene lógica especial para detectar tablas de parametrización
-- - laboratory_parametrization usa 'material' en lugar de 'parameter'
-- - El middleware maneja este caso especial correctamente
-- ================================================================
