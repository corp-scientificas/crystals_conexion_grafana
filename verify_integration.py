#!/usr/bin/env python3
"""
Script de Verificación de Integración de Nuevas Tablas
========================================================

Este script verifica que la integración de las 9 nuevas tablas
esté correcta en todos los componentes del ecosistema.

Uso:
    python verify_integration.py
"""

import os
import sys
import psycopg2
from psycopg2.extras import RealDictCursor

# ============================================
# CONFIGURACIÓN
# ============================================
DATABASE_URL = "postgres://postgres.iwmrkcuuhvygchesovwl:Soporte!2025@aws-1-us-east-1.pooler.supabase.com:5432/postgres?sslmode=require"

PARTITIONS = [3, 4, 5]

NEW_TABLES = [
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

# ============================================
# FUNCIONES DE VERIFICACIÓN
# ============================================

def print_header(title):
    """Imprime un encabezado con formato"""
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)

def print_success(message):
    """Imprime mensaje de éxito"""
    print(f"  ✅ {message}")

def print_error(message):
    """Imprime mensaje de error"""
    print(f"  ❌ {message}")

def print_warning(message):
    """Imprime mensaje de advertencia"""
    print(f"  ⚠️  {message}")

def print_info(message):
    """Imprime mensaje informativo"""
    print(f"  ℹ️  {message}")

def verify_database_connection():
    """Verifica conexión a base de datos"""
    print_header("1. VERIFICACIÓN DE CONEXIÓN A BASE DE DATOS")
    
    try:
        conn = psycopg2.connect(DATABASE_URL)
        cursor = conn.cursor()
        cursor.execute("SELECT version();")
        version = cursor.fetchone()[0]
        print_success("Conexión exitosa a PostgreSQL")
        print_info(f"Versión: {version[:50]}...")
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print_error(f"Error de conexión: {e}")
        return False

def verify_notify_function():
    """Verifica que exista la función notify_table_change"""
    print_header("2. VERIFICACIÓN DE FUNCIÓN notify_table_change()")
    
    try:
        conn = psycopg2.connect(DATABASE_URL)
        cursor = conn.cursor()
        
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
            print_success("Función notify_table_change() existe")
            return True
        else:
            print_error("Función notify_table_change() NO existe")
            print_info("Ejecuta: python create_triggers_extended.py")
            return False
            
    except Exception as e:
        print_error(f"Error verificando función: {e}")
        return False
    finally:
        cursor.close()
        conn.close()

def verify_tables_exist():
    """Verifica que las tablas particionadas existan"""
    print_header("3. VERIFICACIÓN DE TABLAS PARTICIONADAS")
    
    try:
        conn = psycopg2.connect(DATABASE_URL)
        cursor = conn.cursor()
        
        total_tables = 0
        missing_tables = []
        
        for table in NEW_TABLES:
            for p_id in PARTITIONS:
                partition_table = f"{table}_p{p_id}"
                
                cursor.execute("""
                    SELECT EXISTS (
                        SELECT 1 
                        FROM information_schema.tables 
                        WHERE table_schema = 'public' 
                        AND table_name = %s
                    );
                """, (partition_table,))
                
                exists = cursor.fetchone()[0]
                
                if exists:
                    total_tables += 1
                else:
                    missing_tables.append(partition_table)
        
        expected_tables = len(NEW_TABLES) * len(PARTITIONS)
        
        if total_tables == expected_tables:
            print_success(f"Todas las tablas existen ({total_tables}/{expected_tables})")
            return True
        else:
            print_warning(f"Tablas encontradas: {total_tables}/{expected_tables}")
            if missing_tables:
                print_info("Tablas faltantes:")
                for table in missing_tables:
                    print(f"     - {table}")
            return False
            
    except Exception as e:
        print_error(f"Error verificando tablas: {e}")
        return False
    finally:
        cursor.close()
        conn.close()

def verify_triggers():
    """Verifica que los triggers estén creados"""
    print_header("4. VERIFICACIÓN DE TRIGGERS")
    
    try:
        conn = psycopg2.connect(DATABASE_URL)
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Buscar todos los triggers de las nuevas tablas
        cursor.execute("""
            SELECT 
                trigger_name, 
                event_object_table
            FROM information_schema.triggers 
            WHERE trigger_name LIKE 'notify_crystals_data_%'
               OR trigger_name LIKE 'notify_laboratory_%'
            ORDER BY event_object_table;
        """)
        
        triggers = cursor.fetchall()
        
        expected_triggers = len(NEW_TABLES) * len(PARTITIONS)
        found_triggers = len(triggers)
        
        if found_triggers == expected_triggers:
            print_success(f"Todos los triggers existen ({found_triggers}/{expected_triggers})")
            
            # Mostrar algunos ejemplos
            print_info("Ejemplos de triggers creados:")
            for trigger in triggers[:3]:
                print(f"     - {trigger['trigger_name']} en {trigger['event_object_table']}")
            if found_triggers > 3:
                print(f"     ... y {found_triggers - 3} más")
            
            return True
        else:
            print_warning(f"Triggers encontrados: {found_triggers}/{expected_triggers}")
            print_info("Ejecuta: python create_triggers_extended.py")
            return False
            
    except Exception as e:
        print_error(f"Error verificando triggers: {e}")
        return False
    finally:
        cursor.close()
        conn.close()

def verify_middleware_config():
    """Verifica configuración del middleware"""
    print_header("5. VERIFICACIÓN DE CONFIGURACIÓN DEL MIDDLEWARE")
    
    middleware_path = "middleware/app.py"
    
    if not os.path.exists(middleware_path):
        print_error(f"Archivo no encontrado: {middleware_path}")
        return False
    
    try:
        with open(middleware_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        found_tables = []
        missing_tables = []
        
        for table in NEW_TABLES:
            # Buscar el nombre de la tabla en el NODE_MAP
            if f'"{table}"' in content or f"'{table}'" in content:
                found_tables.append(table)
            else:
                missing_tables.append(table)
        
        if len(found_tables) == len(NEW_TABLES):
            print_success(f"Todas las tablas configuradas en NODE_MAP ({len(found_tables)}/{len(NEW_TABLES)})")
            return True
        else:
            print_warning(f"Tablas configuradas: {len(found_tables)}/{len(NEW_TABLES)}")
            if missing_tables:
                print_info("Tablas faltantes en NODE_MAP:")
                for table in missing_tables:
                    print(f"     - {table}")
            print_info("Ver: middleware/INSTRUCCIONES_ACTUALIZACION.py")
            return False
            
    except Exception as e:
        print_error(f"Error leyendo middleware/app.py: {e}")
        return False

def verify_server_opcua_config():
    """Verifica configuración del server OPCUA"""
    print_header("6. VERIFICACIÓN DE CONFIGURACIÓN DEL SERVER OPCUA")
    
    server_path = "server-opcua/server.py"
    
    if not os.path.exists(server_path):
        print_error(f"Archivo no encontrado: {server_path}")
        return False
    
    try:
        with open(server_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        found_tables = []
        missing_tables = []
        
        for table in NEW_TABLES:
            # Buscar el nombre de la tabla en NODE_STRUCTURE
            if f'"{table}"' in content or f"'{table}'" in content:
                found_tables.append(table)
            else:
                missing_tables.append(table)
        
        if len(found_tables) == len(NEW_TABLES):
            print_success(f"Todas las tablas configuradas en NODE_STRUCTURE ({len(found_tables)}/{len(NEW_TABLES)})")
            return True
        else:
            print_warning(f"Tablas configuradas: {len(found_tables)}/{len(NEW_TABLES)}")
            if missing_tables:
                print_info("Tablas faltantes en NODE_STRUCTURE:")
                for table in missing_tables:
                    print(f"     - {table}")
            print_info("Ver: server-opcua/INSTRUCCIONES_ACTUALIZACION.py")
            return False
            
    except Exception as e:
        print_error(f"Error leyendo server-opcua/server.py: {e}")
        return False

def verify_exporter_config():
    """Verifica configuración del exporter"""
    print_header("7. VERIFICACIÓN DE CONFIGURACIÓN DEL EXPORTER")
    
    exporter_path = "exporter-go/config.yaml"
    
    if not os.path.exists(exporter_path):
        print_error(f"Archivo no encontrado: {exporter_path}")
        return False
    
    try:
        with open(exporter_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        found_tables = []
        missing_tables = []
        
        for table in NEW_TABLES:
            # Buscar referencias a la tabla en los node_ids
            if table in content:
                found_tables.append(table)
            else:
                missing_tables.append(table)
        
        if len(found_tables) == len(NEW_TABLES):
            print_success(f"Todas las tablas configuradas en config.yaml ({len(found_tables)}/{len(NEW_TABLES)})")
            
            # Contar tags aproximados
            tag_count = content.count('node_id: ns=2;s=')
            print_info(f"Total de tags configurados: ~{tag_count}")
            
            return True
        else:
            print_warning(f"Tablas configuradas: {len(found_tables)}/{len(NEW_TABLES)}")
            if missing_tables:
                print_info("Tablas faltantes en config.yaml:")
                for table in missing_tables:
                    print(f"     - {table}")
            print_info("Ver: exporter-go/config_new_tables.yaml")
            return False
            
    except Exception as e:
        print_error(f"Error leyendo exporter-go/config.yaml: {e}")
        return False

def generate_report(results):
    """Genera reporte final"""
    print_header("REPORTE FINAL DE VERIFICACIÓN")
    
    total_checks = len(results)
    passed_checks = sum(1 for r in results.values() if r)
    
    print(f"\n  Verificaciones completadas: {passed_checks}/{total_checks}")
    print()
    
    for check_name, result in results.items():
        if result:
            print_success(check_name)
        else:
            print_error(check_name)
    
    print()
    
    if passed_checks == total_checks:
        print("  " + "🎉" * 20)
        print("  ✅ ¡TODAS LAS VERIFICACIONES PASARON!")
        print("  🎉" * 20)
        print("\n  ✨ El sistema está listo para las nuevas tablas")
        print()
        return True
    else:
        print("  " + "⚠️ " * 20)
        print("  ❌ ALGUNAS VERIFICACIONES FALLARON")
        print("  " + "⚠️ " * 20)
        print("\n  📋 Revisa los errores y advertencias arriba")
        print("  📖 Consulta: INTEGRACION_NUEVAS_TABLAS_README.md")
        print()
        return False

# ============================================
# MAIN
# ============================================

def main():
    """Función principal"""
    print()
    print("="*70)
    print("  🔍 VERIFICACIÓN DE INTEGRACIÓN DE NUEVAS TABLAS")
    print("="*70)
    print()
    print(f"  Verificando integración de {len(NEW_TABLES)} nuevas tablas")
    print(f"  Particiones: {PARTITIONS}")
    print(f"  Total de triggers esperados: {len(NEW_TABLES) * len(PARTITIONS)}")
    print()
    
    results = {}
    
    # Ejecutar verificaciones
    results["Conexión a Base de Datos"] = verify_database_connection()
    results["Función notify_table_change()"] = verify_notify_function()
    results["Tablas Particionadas"] = verify_tables_exist()
    results["Triggers"] = verify_triggers()
    results["Configuración Middleware"] = verify_middleware_config()
    results["Configuración Server OPCUA"] = verify_server_opcua_config()
    results["Configuración Exporter"] = verify_exporter_config()
    
    # Generar reporte
    all_passed = generate_report(results)
    
    # Exit code
    sys.exit(0 if all_passed else 1)

if __name__ == "__main__":
    main()
