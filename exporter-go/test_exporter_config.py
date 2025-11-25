#!/usr/bin/env python3
"""
Test para verificar tags en config.docker.yaml del Exporter
"""
import yaml

def analyze_exporter_config():
    print("="*80)
    print("TEST EXPORTER - ANÁLISIS DE CONFIG.DOCKER.YAML")
    print("="*80)
    
    # Cargar archivo YAML
    with open('config.docker.yaml', 'r') as file:
        config = yaml.safe_load(file)
    
    tags = config.get('tags', [])
    
    print(f"\n📊 Configuración general:")
    print(f"   - cache_ttl: {config.get('cache_ttl')}")
    print(f"   - opcua_endpoint: {config.get('opcua_endpoint')}")
    print(f"   - opcua_timeout: {config.get('opcua_timeout')}")
    print(f"   - worker_pool: {config.get('worker_pool')}")
    print(f"   - read_interval: {config.get('read_interval')}")
    print(f"\n📝 Total de tags: {len(tags)}")
    
    # Agrupar tags por fábrica
    factories = {}
    for tag in tags:
        ingenio = tag.get('ingenio', 'unknown')
        if ingenio not in factories:
            factories[ingenio] = []
        factories[ingenio].append(tag)
    
    print(f"\n🏭 Fábricas encontradas: {len(factories)}")
    for factory, factory_tags in factories.items():
        print(f"   - {factory}: {len(factory_tags)} tags")
    
    # Analizar estructura de node_ids
    print("\n" + "="*80)
    print("ANÁLISIS DE NODE_IDS POR FÁBRICA")
    print("="*80)
    
    for factory in sorted(factories.keys()):
        factory_tags = factories[factory]
        print(f"\n🏭 FÁBRICA: {factory.upper()} ({len(factory_tags)} tags)")
        print("-" * 80)
        
        # Agrupar por tabla
        tables = {}
        for tag in factory_tags:
            node_id = tag.get('node_id', '')
            # Extraer tabla del node_id: ns=2;s=alta.laboratory_data.bx_masa_c
            if ';s=' in node_id:
                parts = node_id.split(';s=')[1].split('.')
                if len(parts) >= 3:
                    table_name = parts[1]
                    if table_name not in tables:
                        tables[table_name] = []
                    tables[table_name].append(tag)
        
        print(f"\n  📋 Tablas ({len(tables)}):")
        for table_name in sorted(tables.keys()):
            table_tags = tables[table_name]
            print(f"     {table_name}: {len(table_tags)} tags")
            
            # Mostrar primeros 3 ejemplos
            for i, tag in enumerate(table_tags[:3]):
                node_id = tag.get('node_id', '')
                alias = tag.get('alias', '')
                print(f"        {i+1}. {node_id}")
                print(f"           alias: {alias}")
            if len(table_tags) > 3:
                print(f"        ... ({len(table_tags) - 3} tags más)")
    
    # Verificar formato de node_ids
    print("\n" + "="*80)
    print("VERIFICACIÓN DE FORMATO")
    print("="*80)
    
    format_errors = []
    expected_pattern = "ns=2;s=FACTORY_CODE.table.column"
    
    for tag in tags:
        node_id = tag.get('node_id', '')
        ingenio = tag.get('ingenio', '')
        
        # Verificar que comience con ns=2;s=
        if not node_id.startswith('ns=2;s='):
            format_errors.append(f"❌ {node_id} no comienza con 'ns=2;s='")
            continue
        
        # Verificar que tenga el formato correcto
        parts = node_id.split(';s=')[1].split('.')
        if len(parts) < 3:
            format_errors.append(f"❌ {node_id} no tiene suficientes partes (esperado: factory.table.column)")
            continue
        
        # Verificar que la fábrica coincida
        factory_in_node = parts[0]
        if factory_in_node != ingenio:
            format_errors.append(f"❌ {node_id} - fábrica en node_id ({factory_in_node}) no coincide con ingenio ({ingenio})")
    
    if format_errors:
        print(f"\n❌ Se encontraron {len(format_errors)} errores:")
        for error in format_errors[:10]:  # Mostrar solo los primeros 10
            print(f"   {error}")
        if len(format_errors) > 10:
            print(f"   ... y {len(format_errors) - 10} errores más")
    else:
        print(f"\n✅ Todos los tags tienen el formato correcto")
        print(f"   Patrón verificado: {expected_pattern}")
        print(f"   Total verificados: {len(tags)} tags")
    
    # Estadísticas finales
    print("\n" + "="*80)
    print("RESUMEN ESTADÍSTICO")
    print("="*80)
    print(f"\n   Total de tags: {len(tags)}")
    print(f"   Fábricas: {len(factories)} ({', '.join(sorted(factories.keys()))})")
    
    for factory in sorted(factories.keys()):
        print(f"\n   📊 {factory.upper()}:")
        factory_tags = factories[factory]
        tables = {}
        for tag in factory_tags:
            node_id = tag.get('node_id', '')
            if ';s=' in node_id:
                parts = node_id.split(';s=')[1].split('.')
                if len(parts) >= 3:
                    table_name = parts[1]
                    tables[table_name] = tables.get(table_name, 0) + 1
        
        for table_name in sorted(tables.keys()):
            print(f"      - {table_name}: {tables[table_name]} tags")
        print(f"      TOTAL: {len(factory_tags)} tags")
    
    # Calcular total esperado
    expected_total = len(factories) * 91  # 91 campos por fábrica
    print(f"\n   Cálculo esperado: {len(factories)} fábricas × 91 campos = {expected_total} tags")
    if len(tags) == expected_total:
        print(f"   ✅ El número de tags coincide con lo esperado")
    else:
        print(f"   ⚠️  Diferencia: {len(tags)} tags encontrados vs {expected_total} esperados")
    
    print("\n" + "="*80)
    
    return config, tags, factories

# Ejecutar análisis
print("\n")
config, tags, factories = analyze_exporter_config()

# Extraer lista de node_ids únicos para comparación posterior
node_ids = sorted([tag.get('node_id', '') for tag in tags])
print("\n📝 Guardando lista de node_ids para comparación...")
with open('exporter_node_ids.txt', 'w') as f:
    for node_id in node_ids:
        f.write(f"{node_id}\n")
print(f"✅ Lista guardada en: exporter_node_ids.txt ({len(node_ids)} node_ids)")
print("\n" + "="*80)
