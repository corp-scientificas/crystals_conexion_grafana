-- Particion p3 (laura)
DROP TRIGGER IF EXISTS notify_analysis_categories_p3 ON analysis_categories_p3;
CREATE TRIGGER notify_analysis_categories_p3 AFTER INSERT OR UPDATE ON analysis_categories_p3 FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_analysis_results_p3 ON analysis_results_p3;
CREATE TRIGGER notify_analysis_results_p3 AFTER INSERT OR UPDATE ON analysis_results_p3 FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_historic_analysis_data_p3 ON historic_analysis_data_p3;
CREATE TRIGGER notify_historic_analysis_data_p3 AFTER INSERT OR UPDATE ON historic_analysis_data_p3 FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_historic_reports_p3 ON historic_reports_p3;
CREATE TRIGGER notify_historic_reports_p3 AFTER INSERT OR UPDATE ON historic_reports_p3 FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_laboratory_data_p3 ON laboratory_data_p3;
CREATE TRIGGER notify_laboratory_data_p3 AFTER INSERT OR UPDATE ON laboratory_data_p3 FOR EACH ROW EXECUTE FUNCTION notify_table_change();


-- Particion p4 (andres)
DROP TRIGGER IF EXISTS notify_analysis_categories_p4 ON analysis_categories_p4;
CREATE TRIGGER notify_analysis_categories_p4 AFTER INSERT OR UPDATE ON analysis_categories_p4 FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_analysis_results_p4 ON analysis_results_p4;
CREATE TRIGGER notify_analysis_results_p4 AFTER INSERT OR UPDATE ON analysis_results_p4 FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_historic_analysis_data_p4 ON historic_analysis_data_p4;
CREATE TRIGGER notify_historic_analysis_data_p4 AFTER INSERT OR UPDATE ON historic_analysis_data_p4 FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_historic_reports_p4 ON historic_reports_p4;
CREATE TRIGGER notify_historic_reports_p4 AFTER INSERT OR UPDATE ON historic_reports_p4 FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_laboratory_data_p4 ON laboratory_data_p4;
CREATE TRIGGER notify_laboratory_data_p4 AFTER INSERT OR UPDATE ON laboratory_data_p4 FOR EACH ROW EXECUTE FUNCTION notify_table_change();


-- Particion p5 (sebastian)
DROP TRIGGER IF EXISTS notify_analysis_categories_p5 ON analysis_categories_p5;
CREATE TRIGGER notify_analysis_categories_p5 AFTER INSERT OR UPDATE ON analysis_categories_p5 FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_analysis_results_p5 ON analysis_results_p5;
CREATE TRIGGER notify_analysis_results_p5 AFTER INSERT OR UPDATE ON analysis_results_p5 FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_historic_analysis_data_p5 ON historic_analysis_data_p5;
CREATE TRIGGER notify_historic_analysis_data_p5 AFTER INSERT OR UPDATE ON historic_analysis_data_p5 FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_historic_reports_p5 ON historic_reports_p5;
CREATE TRIGGER notify_historic_reports_p5 AFTER INSERT OR UPDATE ON historic_reports_p5 FOR EACH ROW EXECUTE FUNCTION notify_table_change();

DROP TRIGGER IF EXISTS notify_laboratory_data_p5 ON laboratory_data_p5;
CREATE TRIGGER notify_laboratory_data_p5 AFTER INSERT OR UPDATE ON laboratory_data_p5 FOR EACH ROW EXECUTE FUNCTION notify_table_change();
