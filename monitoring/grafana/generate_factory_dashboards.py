#!/usr/bin/env python3
"""
Generador de Dashboards de Grafana Multi-Fábrica
Crea un dashboard por fábrica con las mismas métricas pero prefijadas con el código de fábrica
"""
import os
import json
import psycopg2
from psycopg2.extras import RealDictCursor

DATABASE_URL = "postgres://postgres.iwmrkcuuhvygchesovwl:Soporte!2025@aws-1-us-east-1.pooler.supabase.com:5432/postgres?sslmode=require"

def get_all_factories():
    """Obtiene todas las fábricas de la base de datos"""
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute("SELECT id, code, name FROM factory ORDER BY id;")
    factories = cursor.fetchall()
    cursor.close()
    conn.close()
    return [dict(factory) for factory in factories]

def load_template_dashboard():
    """Carga el dashboard template desde opcua_overview.json"""
    template_path = "monitoring/grafana/dashboards/opcua_overview.json"
    with open(template_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def create_factory_dashboard(template, factory_code, factory_name, factory_id):
    """
    Crea un dashboard específico para una fábrica
    
    Transforma:
      laboratory_data_pza_licor → alta_laboratory_data_pza_licor
      
    Actualiza:
      - title: "OPC UA Overview" → "Alta Mogiana - OPC UA Overview"
      - uid: "opcua_overview" → "opcua_overview_alta"
      - todas las queries para incluir prefijo de fábrica
    """
    dashboard = json.loads(json.dumps(template))  # Deep copy
    
    # Actualizar metadata del dashboard
    dashboard['title'] = f"{factory_name} - Monitoreo de Cristales"
    dashboard['uid'] = f"opcua_overview_{factory_code}"
    
    # Actualizar tags
    if 'tags' not in dashboard:
        dashboard['tags'] = []
    dashboard['tags'].append(factory_code)
    dashboard['tags'].append(factory_name)
    
    # Actualizar todos los paneles
    for panel in dashboard.get('panels', []):
        # Actualizar título del panel si contiene referencias genéricas
        if 'title' in panel:
            original_title = panel['title']
            panel['title'] = f"{factory_name} - {original_title}"
        
        # Actualizar queries de Prometheus
        if 'targets' in panel:
            for target in panel['targets']:
                if 'expr' in target:
                    # Reemplazar métricas sin prefijo por métricas con prefijo de fábrica
                    # Ejemplo: laboratory_data_pza_licor → alta_laboratory_data_pza_licor
                    original_expr = target['expr']
                    
                    # Agregar prefijo de fábrica a todas las métricas
                    # Las métricas generadas por el exporter tienen formato: {factory_code}_{table}_{field}
                    # Si la query original es "laboratory_data_pza_licor", se convierte en "alta_laboratory_data_pza_licor"
                    if not original_expr.startswith(factory_code + '_'):
                        target['expr'] = f"{factory_code}_{original_expr}"
                    
                    # Actualizar legendFormat si existe
                    if 'legendFormat' in target:
                        original_legend = target['legendFormat']
                        target['legendFormat'] = f"[{factory_code.upper()}] {original_legend}"
    
    return dashboard

def generate_provisioning_config(factories):
    """
    Genera el archivo dashboard.yml para provisioning de Grafana
    Crea una carpeta por fábrica
    """
    provisioning_config = {
        "apiVersion": 1,
        "providers": []
    }
    
    for factory in factories:
        factory_code = factory['code']
        factory_name = factory['name']
        
        provider = {
            "name": factory_name,
            "orgId": 1,
            "folder": factory_name,
            "type": "file",
            "disableDeletion": False,
            "editable": True,
            "options": {
                "path": f"/etc/grafana/provisioning/dashboards/{factory_code}"
            }
        }
        provisioning_config['providers'].append(provider)
    
    return provisioning_config

def main():
    print("="*80)
    print("GENERADOR DE DASHBOARDS GRAFANA MULTI-FÁBRICA")
    print("="*80)
    
    # Obtener fábricas
    print("\n🏭 Consultando fábricas...")
    factories = get_all_factories()
    print(f"✅ Encontradas {len(factories)} fábrica(s):")
    for f in factories:
        print(f"   - {f['code']} (ID={f['id']}, {f['name']})")
    
    # Cargar template
    print("\n📄 Cargando dashboard template...")
    template = load_template_dashboard()
    print(f"✅ Template cargado: {template.get('title', 'Sin título')}")
    print(f"   Paneles: {len(template.get('panels', []))}")
    
    # Crear directorio base para dashboards si no existe
    base_dashboard_dir = "monitoring/grafana/dashboards"
    
    # Generar dashboards por fábrica
    print("\n" + "="*80)
    print("GENERANDO DASHBOARDS POR FÁBRICA")
    print("="*80)
    
    for factory in factories:
        factory_code = factory['code']
        factory_name = factory['name']
        factory_id = factory['id']
        
        print(f"\n🏭 Fábrica: {factory_name} ({factory_code})")
        
        # Crear directorio para esta fábrica
        factory_dir = os.path.join(base_dashboard_dir, factory_code)
        os.makedirs(factory_dir, exist_ok=True)
        print(f"   📁 Directorio: {factory_dir}")
        
        # Generar dashboard
        dashboard = create_factory_dashboard(template, factory_code, factory_name, factory_id)
        
        # Guardar dashboard
        dashboard_path = os.path.join(factory_dir, f"{factory_code}_overview.json")
        with open(dashboard_path, 'w', encoding='utf-8') as f:
            json.dump(dashboard, f, indent=2, ensure_ascii=False)
        
        print(f"   ✅ Dashboard generado: {dashboard_path}")
        print(f"      - Title: {dashboard['title']}")
        print(f"      - UID: {dashboard['uid']}")
        print(f"      - Paneles: {len(dashboard.get('panels', []))}")
    
    # Generar configuración de provisioning
    print("\n" + "="*80)
    print("GENERANDO CONFIGURACIÓN DE PROVISIONING")
    print("="*80)
    
    provisioning_config = generate_provisioning_config(factories)
    provisioning_path = "monitoring/grafana/provisioning/dashboards/dashboard.yml"
    
    with open(provisioning_path, 'w', encoding='utf-8') as f:
        # YAML manual para evitar dependencia de PyYAML
        f.write("apiVersion: 1\n\n")
        f.write("providers:\n")
        for provider in provisioning_config['providers']:
            f.write(f"  - name: '{provider['name']}'\n")
            f.write(f"    orgId: {provider['orgId']}\n")
            f.write(f"    folder: '{provider['folder']}'\n")
            f.write(f"    type: {provider['type']}\n")
            f.write(f"    disableDeletion: {str(provider['disableDeletion']).lower()}\n")
            f.write(f"    editable: {str(provider['editable']).lower()}\n")
            f.write(f"    options:\n")
            f.write(f"      path: {provider['options']['path']}\n")
            f.write("\n")
    
    print(f"✅ Archivo de provisioning generado: {provisioning_path}")
    print(f"   Providers configurados: {len(provisioning_config['providers'])}")
    
    # Resumen final
    print("\n" + "="*80)
    print("RESUMEN")
    print("="*80)
    print(f"\n✅ Dashboards generados: {len(factories)}")
    print(f"\n📊 Estructura de carpetas en Grafana:")
    for factory in factories:
        print(f"   📁 {factory['name']}/")
        print(f"      └── {factory['code']}_overview.json")
    
    print("\n🎯 Próximos pasos:")
    print("   1. Reconstruir contenedor de Grafana:")
    print("      docker-compose restart grafana")
    print("\n   2. Acceder a Grafana y verificar carpetas:")
    print("      http://localhost:3000")
    print("\n   3. Cada fábrica tendrá su propia carpeta con su dashboard")
    
    print("\n" + "="*80)

if __name__ == "__main__":
    main()
