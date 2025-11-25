#!/usr/bin/env python3
"""
Script de corrección de dashboards multi-fábrica
Corrige queries que tienen problemas con prefijos y funciones
"""
import os
import json
import re
import glob

def get_all_factories():
    """Obtiene todas las fábricas detectando las carpetas en dashboards/"""
    base_dir = "monitoring/grafana/dashboards"
    factories = []
    
    # Buscar todas las carpetas (excepto la raíz)
    for item in os.listdir(base_dir):
        item_path = os.path.join(base_dir, item)
        if os.path.isdir(item_path):
            # Mapeo de códigos a nombres
            factory_names = {
                'alta': 'Alta Mogiana',
                'inca': 'Incauca',
                'providencia': 'Providencia'
            }
            factory_name = factory_names.get(item, item.capitalize())
            factories.append({
                'code': item,
                'name': factory_name,
                'id': len(factories) + 1
            })
    
    return sorted(factories, key=lambda x: x['code'])

def fix_query(query, factory_code):
    """
    Corrige una query de Prometheus
    
    Problemas a corregir:
    1. {factory}_avg_over_time(...) → avg_over_time(...)
    2. laboratory_data_pza_licor → {factory}_laboratory_data_pza_licor
    3. analysis_results_* → {factory}_analysis_results_*
    4. historic_reports_* → {factory}_historic_reports_*
    5. ingenio="demo" → ingenio="{factory}"
    6. {factory}_100 → 100 (constantes numéricas)
    7. {factory}_( → ( (paréntesis mal prefijados)
    """
    original_query = query
    
    # 1. Remover prefijo incorrecto de funciones de agregación
    # Ej: alta_avg_over_time(...) → avg_over_time(...)
    query = re.sub(
        rf'{factory_code}_(avg_over_time|rate|increase|sum|min|max|count)',
        r'\1',
        query
    )
    
    # 2. Remover prefijo de constantes numéricas
    # Ej: alta_100 → 100
    query = re.sub(
        rf'{factory_code}_(\d+)',
        r'\1',
        query
    )
    
    # 3. Remover prefijo de paréntesis
    # Ej: alta_( → (
    query = re.sub(
        rf'{factory_code}_\(',
        r'(',
        query
    )
    
    # 4. Agregar prefijo de fábrica a métricas que no lo tienen
    # Solo aplicar a métricas que empiezan con nuestras tablas conocidas
    tables = [
        'laboratory_data',
        'analysis_results', 
        'historic_reports',
        'process_data'
    ]
    
    for table in tables:
        # Patrón: buscar tabla sin prefijo que no esté ya prefijada
        # Usa negative lookbehind para evitar duplicar prefijo
        pattern = rf'(?<!{factory_code}_){table}_'
        replacement = f'{factory_code}_{table}_'
        query = re.sub(pattern, replacement, query)
    
    # 5. Actualizar labels ingenio="demo" → ingenio="{factory}"
    query = re.sub(
        r'ingenio="demo"',
        f'ingenio="{factory_code}"',
        query
    )
    
    if query != original_query:
        print(f"      ⚠️  Query corregida:")
        print(f"         ANTES: {original_query[:80]}...")
        print(f"         DESPUÉS: {query[:80]}...")
    
    return query

def fix_dashboard(dashboard_path, factory_code, factory_name):
    """Corrige todas las queries de un dashboard"""
    print(f"\n🔧 Procesando: {dashboard_path}")
    
    with open(dashboard_path, 'r', encoding='utf-8') as f:
        dashboard = json.load(f)
    
    queries_fixed = 0
    panels_processed = 0
    
    # Procesar todos los paneles
    for panel in dashboard.get('panels', []):
        panels_processed += 1
        
        # Procesar targets (queries de Prometheus)
        if 'targets' in panel:
            for target in panel['targets']:
                if 'expr' in target:
                    original_expr = target['expr']
                    fixed_expr = fix_query(original_expr, factory_code)
                    
                    if fixed_expr != original_expr:
                        target['expr'] = fixed_expr
                        queries_fixed += 1
                
                # Actualizar legendFormat si tiene referencias incorrectas
                if 'legendFormat' in target:
                    legend = target['legendFormat']
                    # Asegurar que tenga el prefijo correcto de fábrica
                    if not legend.startswith(f"[{factory_code.upper()}]"):
                        if legend.startswith("[DEMO]") or legend.startswith("[ALTA]") or legend.startswith("[INCA]"):
                            # Reemplazar prefijo existente
                            target['legendFormat'] = re.sub(
                                r'^\[.*?\]',
                                f'[{factory_code.upper()}]',
                                legend
                            )
                        else:
                            # Agregar prefijo
                            target['legendFormat'] = f"[{factory_code.upper()}] {legend}"
        
        # Procesar paneles anidados (rows)
        if 'panels' in panel:
            for sub_panel in panel['panels']:
                if 'targets' in sub_panel:
                    for target in sub_panel['targets']:
                        if 'expr' in target:
                            original_expr = target['expr']
                            fixed_expr = fix_query(original_expr, factory_code)
                            
                            if fixed_expr != original_expr:
                                target['expr'] = fixed_expr
                                queries_fixed += 1
    
    # Guardar dashboard corregido
    with open(dashboard_path, 'w', encoding='utf-8') as f:
        json.dump(dashboard, f, indent=2, ensure_ascii=False)
    
    print(f"   ✅ Paneles procesados: {panels_processed}")
    print(f"   ✅ Queries corregidas: {queries_fixed}")
    
    return queries_fixed

def main():
    print("="*80)
    print("CORRECCIÓN DE DASHBOARDS GRAFANA MULTI-FÁBRICA")
    print("="*80)
    
    # Obtener fábricas
    print("\n🏭 Consultando fábricas...")
    factories = get_all_factories()
    print(f"✅ Encontradas {len(factories)} fábrica(s):")
    for f in factories:
        print(f"   - {f['code']} (ID={f['id']}, {f['name']})")
    
    # Procesar dashboards por fábrica
    print("\n" + "="*80)
    print("CORRIGIENDO DASHBOARDS")
    print("="*80)
    
    total_queries_fixed = 0
    
    for factory in factories:
        factory_code = factory['code']
        factory_name = factory['name']
        
        print(f"\n🏭 Fábrica: {factory_name} ({factory_code})")
        
        # Buscar dashboard de esta fábrica
        dashboard_path = f"monitoring/grafana/dashboards/{factory_code}/{factory_code}_overview.json"
        
        if not os.path.exists(dashboard_path):
            print(f"   ⚠️  Dashboard no encontrado: {dashboard_path}")
            continue
        
        queries_fixed = fix_dashboard(dashboard_path, factory_code, factory_name)
        total_queries_fixed += queries_fixed
    
    # Resumen
    print("\n" + "="*80)
    print("RESUMEN")
    print("="*80)
    print(f"\n✅ Dashboards procesados: {len(factories)}")
    print(f"✅ Total de queries corregidas: {total_queries_fixed}")
    
    print("\n🎯 Próximos pasos:")
    print("   1. Reiniciar Grafana para recargar dashboards:")
    print("      docker compose restart grafana")
    print("\n   2. Verificar dashboards en http://localhost:3000")
    print("      - Carpeta 'Alta Mogiana' → Dashboard con métricas alta_*")
    print("      - Carpeta 'Incauca' → Dashboard con métricas inca_*")

if __name__ == '__main__':
    main()
