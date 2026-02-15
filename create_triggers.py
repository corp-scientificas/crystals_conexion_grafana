import psycopg2
import os

# Database connection string
DATABASE_URL = "postgres://postgres.iwmrkcuuhvygchesovwl:Soporte!2025@aws-1-us-east-1.pooler.supabase.com:5432/postgres?sslmode=require"

PARTITIONS = [3, 4, 5]
TABLES = [
    "analysis_categories",
    "analysis_results",
    "historic_analysis_data", 
    "historic_reports",
    "laboratory_data"
]

def create_triggers():
    try:
        conn = psycopg2.connect(DATABASE_URL)
        conn.autocommit = True
        cursor = conn.cursor()
        
        print("🔌 Connected to database.")
        
        for p_id in PARTITIONS:
            print(f"\n🏗️  Processing Partition p{p_id}...")
            
            for table in TABLES:
                partition_table = f"{table}_p{p_id}"
                trigger_name = f"notify_{table}_p{p_id}"
                
                # Check if table exists first (sanity check)
                try:
                    cursor.execute(f"SELECT 1 FROM {partition_table} LIMIT 1")
                except psycopg2.errors.UndefinedTable:
                    print(f"  ⚠️  Table {partition_table} does not exist. Skipping.")
                    continue
                except Exception:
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
                    print(f"     ✅ Success")
                except Exception as e:
                    print(f"     ❌ Error: {e}")
                    
        cursor.close()
        conn.close()
        print("\n✨ Done.")
        
    except Exception as e:
        print(f"❌ Fatal error: {e}")

if __name__ == "__main__":
    create_triggers()
