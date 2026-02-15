import psycopg2
import os

# Database connection string
DATABASE_URL = "postgres://postgres.iwmrkcuuhvygchesovwl:Soporte!2025@aws-1-us-east-1.pooler.supabase.com:5432/postgres?sslmode=require"

PARTITIONS = [3, 4, 5]

# ============================================
# TABLAS EXISTENTES (5 tablas)
# ============================================
EXISTING_TABLES = [
    "analysis_categories",
    "analysis_results",
    "historic_analysis_data", 
    "historic_reports",
    "laboratory_data"
]

# ============================================
# NUEVAS TABLAS (9 tablas)
# ============================================
NEW_TABLES = [
    # Grupo Crystals Parametrization (4 tablas)
    "crystals_data_parametrization",
    "crystals_data_parametrization_ma",
    "crystals_data_parametrization_cv",
    "crystals_data_parametrization_nw_params",
    
    # Grupo Laboratory Parametrization (5 tablas)
    "laboratory_parametrization",
    "laboratory_calculated_refino_parametrization",
    "laboratory_calculated_masa_a_parametrization",
    "laboratory_calculated_masa_b_parametrization",
    "laboratory_calculated_masa_c_parametrization"
]

# Combinar todas las tablas
ALL_TABLES = EXISTING_TABLES + NEW_TABLES

def create_notify_function_if_not_exists(cursor):
    """Crea la función notify_table_change() si no existe"""
    print("\n🔧 Verificando función notify_table_change()...")
    
    try:
        # Verificar si la función existe
        cursor.execute("""
            SELECT EXISTS (
                SELECT 1 
                FROM pg_proc p
                JOIN pg_namespace n ON p.pronamespace = n.oid
                WHERE n.nspname = 'public' 
                AND p.proname = 'notify_table_change'
            );
        """)
        
        exists = cursor.fetchone()[0]
        
        if exists:
            print("   ✅ Función notify_table_change() ya existe")
            return True
        
        # Crear la función
        print("   🔨 Creando función notify_table_change()...")
        cursor.execute("""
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
        """)
        
        print("   ✅ Función creada exitosamente")
        return True
        
    except Exception as e:
        print(f"   ❌ Error con función notify_table_change(): {e}")
        return False

def create_triggers():
    try:
        conn = psycopg2.connect(DATABASE_URL)
        conn.autocommit = True
        cursor = conn.cursor()
        
        print("🔌 Connected to database.")
        
        # Crear función si no existe
        if not create_notify_function_if_not_exists(cursor):
            print("\n❌ No se pudo crear/verificar la función notify_table_change()")
            print("   Por favor, créala manualmente antes de ejecutar este script.")
            return
        
        total_created = 0
        total_skipped = 0
        total_errors = 0
        
        for p_id in PARTITIONS:
            print(f"\n🏗️  Processing Partition p{p_id}...")
            
            for table in ALL_TABLES:
                partition_table = f"{table}_p{p_id}"
                trigger_name = f"notify_{table}_p{p_id}"
                
                # Check if table exists first (sanity check)
                try:
                    cursor.execute(f"SELECT 1 FROM {partition_table} LIMIT 1")
                except psycopg2.errors.UndefinedTable:
                    print(f"  ⚠️  Table {partition_table} does not exist. Skipping.")
                    total_skipped += 1
                    conn.rollback()
                    continue
                except Exception:
                    conn.rollback()
                    pass # Ignore other errors if table is empty
                
                print(f"  🔧 Creating trigger '{trigger_name}' on '{partition_table}'...")
                
                sql = f"""
                DROP TRIGGER IF EXISTS {trigger_name} ON {partition_table};
                CREATE TRIGGER {trigger_name}
                AFTER INSERT OR UPDATE ON {partition_table}
                FOR EACH ROW EXECUTE FUNCTION notify_table_change();
                """
                
                try:
                    cursor.execute(sql)
                    total_created += 1
                    print(f"     ✅ Success")
                except Exception as e:
                    total_errors += 1
                    print(f"     ❌ Error: {e}")
                    conn.rollback()
                    
        cursor.close()
        conn.close()
        
        print("\n" + "="*70)
        print("✨ RESUMEN DE EJECUCIÓN")
        print("="*70)
        print(f"📊 Triggers creados exitosamente: {total_created}")
        print(f"⏭️  Tablas omitidas (no existen):  {total_skipped}")
        print(f"❌ Errores encontrados:           {total_errors}")
        print(f"📋 Total de tablas procesadas:    {len(ALL_TABLES)}")
        print(f"🏭 Total de particiones:          {len(PARTITIONS)}")
        print(f"🎯 Total esperado:                {len(ALL_TABLES) * len(PARTITIONS)}")
        print("="*70)
        
        if total_created > 0:
            print("\n✅ ¡Triggers creados correctamente!")
            print(f"   Canal de notificación: crystals_results")
        
    except Exception as e:
        print(f"❌ Fatal error: {e}")

if __name__ == "__main__":
    print("="*70)
    print("🚀 CREACIÓN DE TRIGGERS PARA NUEVAS TABLAS")
    print("="*70)
    print(f"\n📋 Tablas existentes: {len(EXISTING_TABLES)}")
    for table in EXISTING_TABLES:
        print(f"   - {table}")
    
    print(f"\n📋 Tablas nuevas: {len(NEW_TABLES)}")
    for table in NEW_TABLES:
        print(f"   - {table}")
    
    print(f"\n📊 Total de tablas: {len(ALL_TABLES)}")
    print(f"🏭 Particiones: {PARTITIONS}")
    print(f"🎯 Total de triggers a crear: {len(ALL_TABLES) * len(PARTITIONS)}")
    print("\n" + "="*70)
    
    input("\n⏸️  Presiona ENTER para continuar o Ctrl+C para cancelar...")
    
    create_triggers()
