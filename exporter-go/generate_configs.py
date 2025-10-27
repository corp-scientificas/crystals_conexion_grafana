#!/usr/bin/env python3
"""
Genera archivos de configuración YAML para el exporter-go
Crea un archivo por cada tabla del servidor OPC UA
"""

import yaml
import os

# NODE_STRUCTURE copiado del server.py (actualizado - solo 5 tablas)
NODE_STRUCTURE = {
    "numero": {
        "valor": "Double"
    },
    "analysis_categories": {
        "id": "Int64",
        "historic_reports_id": "Int64",
        "batch_number": "String",
        "username": "String",
        "baking_time": "Double",
        "mass_number": "Int64",
        "time": "String"
    },
    "historic_analysis_data": {
        "id": "Int64",
        "historic_reports_id": "Int64",
        "range_class": "String",
        "object_length": "Double",
        "pct_object_length": "Double",
        "mean_object_length": "Double",
        "object_width": "Double",
        "pct_object_width": "Double",
        "mean_object_width": "Double",
        "long_crystals": "Int64",
        "time": "String"
    },
    "historic_reports": {
        "id": "Int64",
        "time": "String",
        "calibration_id": "Int64",
        "calibration": "Double",
        "correlation": "Double",
        "width_min": "Double",
        "width_max": "Double",
        "width_sd": "Double",
        "width_cv": "Double",
        "width_mean": "Double",
        "width_sum": "Double",
        "width_range": "Double",
        "width_samples": "Int64",
        "height_min": "Double",
        "height_max": "Double",
        "height_sd": "Double",
        "height_cv": "Double",
        "height_mean": "Double",
        "height_sum": "Double",
        "height_range": "Double",
        "height_samples": "Int64"
    },
    "laboratory_data": {
        "id": "Int64",
        "time": "String",
        "pza_licor": "Double",
        "pza_sirope": "Double",
        "pza_masa_refino": "Double",
        "pza_magma_b": "Double",
        "pza_meladura": "Double",
        "pza_masa_a": "Double",
        "pza_lavado_a": "Double",
        "pza_nutsch_a": "Double",
        "pza_magma_c": "Double",
        "pza_miel_a": "Double",
        "pza_masa_b": "Double",
        "pza_nutsch_b": "Double",
        "pza_cr_des": "Double",
        "pza_miel_b": "Double",
        "pza_masa_c": "Double",
        "pza_nutsch_c": "Double",
        "pza_miel_final": "Double",
        "bx_masa_c": "Double",
        "bx_cristal_des": "Double",
        "bx_nutsch_c": "Double",
        "bx_masa_b": "Double",
        "bx_masa_a": "Double",
        "bx_magma_b": "Double",
        "bx_masa_refino": "Double",
        "bx_magma_c": "Double",
        "bx_miel_final": "Double",
        "bx_nutsch_b": "Double",
        "bx_miel_b": "Double",
        "bx_miel_a": "Double",
        "bx_lavado_a": "Double",
        "bx_nutsch_a": "Double",
        "bx_sirope": "Double",
        "bx_del_licor": "Double",
        "bx_meladura": "Double",
        "pol_azuc": "Double",
        "sol_tota_hda_azu": "Double"
    }
    # Nota: analysis_data eliminada - no se usa en producción
}

# Mapeo de tipos a unidades por defecto
TYPE_TO_UNIT = {
    "Int64": "count",
    "Double": "value",
    "String": "text"
}

# Nombres amigables para procesos (solo 5 tablas)
TABLE_TO_PROCESO = {
    "numero": "general",
    "analysis_categories": "analisis_categorias",
    "historic_analysis_data": "analisis_historico",
    "historic_reports": "reportes",
    "laboratory_data": "laboratorio"
}

def generate_config_for_table(table_name, columns):
    """Genera la configuración YAML para una tabla"""
    config = {
        "cache_ttl": 60,
        "opcua_endpoint": "opc.tcp://localhost:4840",
        "opcua_timeout": 5,
        "worker_pool": 4,
        "read_interval": 2,
        "tags": []
    }
    
    proceso = TABLE_TO_PROCESO.get(table_name, table_name)
    
    for column_name, column_type in columns.items():
        node_id = f"ns=2;s={table_name}.{column_name}"
        unidad = TYPE_TO_UNIT.get(column_type, "value")
        
        tag = {
            "node_id": node_id,
            "ingenio": "demo",
            "proceso": proceso,
            "alias": f"{table_name}_{column_name}",
            "unidad": unidad
        }
        config["tags"].append(tag)
    
    return config

def main():
    """Genera todos los archivos de configuración"""
    # Crear directorio configs si no existe
    configs_dir = "configs"
    os.makedirs(configs_dir, exist_ok=True)
    
    print("🚀 Generando archivos de configuración por tabla...\n")
    
    total_tags = 0
    for table_name, columns in NODE_STRUCTURE.items():
        config = generate_config_for_table(table_name, columns)
        
        # Guardar archivo
        filename = f"{configs_dir}/config_{table_name}.yaml"
        with open(filename, 'w') as f:
            yaml.dump(config, f, default_flow_style=False, allow_unicode=True, sort_keys=False)
        
        num_tags = len(config["tags"])
        total_tags += num_tags
        print(f"✅ {filename}")
        print(f"   Tabla: {table_name}")
        print(f"   Tags: {num_tags}")
        print()
    
    # Crear config principal que incluye todas las tablas
    all_config = {
        "cache_ttl": 60,
        "opcua_endpoint": "opc.tcp://localhost:4840",
        "opcua_timeout": 5,
        "worker_pool": 8,
        "read_interval": 2,
        "tags": []
    }
    
    for table_name, columns in NODE_STRUCTURE.items():
        proceso = TABLE_TO_PROCESO.get(table_name, table_name)
        for column_name, column_type in columns.items():
            node_id = f"ns=2;s={table_name}.{column_name}"
            unidad = TYPE_TO_UNIT.get(column_type, "value")
            
            tag = {
                "node_id": node_id,
                "ingenio": "demo",
                "proceso": proceso,
                "alias": f"{table_name}_{column_name}",
                "unidad": unidad
            }
            all_config["tags"].append(tag)
    
    filename = f"{configs_dir}/config_all.yaml"
    with open(filename, 'w') as f:
        yaml.dump(all_config, f, default_flow_style=False, allow_unicode=True, sort_keys=False)
    
    print(f"✅ {filename}")
    print(f"   Todas las tablas combinadas")
    print(f"   Tags: {total_tags}")
    print()
    
    print(f"📊 RESUMEN:")
    print(f"   Total de archivos: {len(NODE_STRUCTURE) + 1}")
    print(f"   Total de tags: {total_tags}")
    print(f"   Tablas: {list(NODE_STRUCTURE.keys())}")
    print()
    print("💡 Uso:")
    print(f"   Por tabla:  ./exporter -config={configs_dir}/config_numero.yaml")
    print(f"   Todas:      ./exporter -config={configs_dir}/config_all.yaml")

if __name__ == "__main__":
    main()
