#!/usr/bin/env python3
"""
Script para replicar dashboards de Grafana adaptándolos para diferentes fábricas.
Copia la configuración de Incauca y la adapta cambiando las métricas y títulos.
"""

import json
import os
import shutil
from pathlib import Path

# Lista de fábricas a las que se replicará el dashboard de Incauca
# Modificar esta lista según sea necesario
FABRICAS = ['alta']

def adaptar_dashboard_para_fabrica(dashboard_json, fabrica):
    """
    Adapta un dashboard JSON cambiando todas las referencias de 'inca' por el nombre de la fábrica.
    """
    # Convertir a string para hacer reemplazos
    dashboard_str = json.dumps(dashboard_json, indent=2, ensure_ascii=False)

    # Reemplazar referencias a Incauca por la fábrica correspondiente
    dashboard_str = dashboard_str.replace('inca_', f'{fabrica}_')
    dashboard_str = dashboard_str.replace('Incauca', fabrica.title())
    dashboard_str = dashboard_str.replace('inca', fabrica.lower())

    # Cambiar el UID y título del dashboard
    dashboard_str = dashboard_str.replace('opcua_overview_inca', f'opcua_overview_{fabrica.lower()}')
    dashboard_str = dashboard_str.replace('Incauca - Monitoreo de Cristales', f'{fabrica.title()} - Monitoreo de Cristales')

    # Cambiar el ID del dashboard
    if fabrica.lower() == 'alta':
        dashboard_str = dashboard_str.replace('"id": 8', '"id": 9')
    elif fabrica.lower() == 'otra':
        dashboard_str = dashboard_str.replace('"id": 8', '"id": 10')

    # Convertir de vuelta a JSON
    return json.loads(dashboard_str)

def main():
    """
    Función principal que replica el dashboard de Incauca para las fábricas especificadas.
    """
    # Rutas
    base_path = Path(__file__).parent
    dashboards_path = base_path / 'monitoring' / 'grafana' / 'dashboards'
    inca_dashboard_path = dashboards_path / 'inca' / 'inca_overview.json'

    print("🚀 Iniciando replicación de dashboards...")
    print(f"📂 Directorio base: {base_path}")
    print(f"📂 Directorio de dashboards: {dashboards_path}")

    # Verificar que existe el dashboard de Incauca
    if not inca_dashboard_path.exists():
        print(f"❌ Error: No se encuentra el dashboard de Incauca en {inca_dashboard_path}")
        return

    print(f"✅ Dashboard de Incauca encontrado: {inca_dashboard_path}")

    # Leer el dashboard de Incauca
    try:
        with open(inca_dashboard_path, 'r', encoding='utf-8') as f:
            inca_dashboard = json.load(f)
        print("✅ Dashboard de Incauca cargado correctamente")
    except Exception as e:
        print(f"❌ Error al cargar el dashboard de Incauca: {e}")
        return

    # Procesar cada fábrica
    for fabrica in FABRICAS:
        print(f"\n🔄 Procesando fábrica: {fabrica.upper()}")

        try:
            # Crear directorio si no existe
            fabrica_dir = dashboards_path / fabrica.lower()
            fabrica_dir.mkdir(exist_ok=True)
            print(f"✅ Directorio creado/verificado: {fabrica_dir}")

            # Adaptar el dashboard
            adapted_dashboard = adaptar_dashboard_para_fabrica(inca_dashboard, fabrica.lower())
            print("✅ Dashboard adaptado para la fábrica")

            # Guardar el dashboard adaptado
            output_path = fabrica_dir / f'{fabrica.lower()}_overview.json'
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(adapted_dashboard, f, indent=2, ensure_ascii=False)

            print(f"✅ Dashboard guardado: {output_path}")

            # Validar que el JSON es correcto
            try:
                with open(output_path, 'r', encoding='utf-8') as f:
                    json.load(f)
                print("✅ JSON validado correctamente")
            except Exception as e:
                print(f"❌ Error de validación JSON: {e}")
                continue

        except Exception as e:
            print(f"❌ Error procesando fábrica {fabrica}: {e}")
            continue

    print("\n🎉 ¡Replicación completada!")
    print(f"📋 Fábricas procesadas: {', '.join(FABRICAS).upper()}")
    print("💡 Para modificar las fábricas a replicar, edita la lista FABRICAS en este script")

if __name__ == "__main__":
    main()