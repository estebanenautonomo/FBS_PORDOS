# PORDOS/scripts/workflow.py
import pandas as pd
import os
import sys

# Añadir el directorio raíz del proyecto al sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.modelos import ParametrosWorkflow
from src.workflow import simular_workflow

def cargar_parametros(ruta_csv):
    """Carga los parámetros desde un CSV y valida con Pydantic."""
    try:
        df = pd.read_csv(ruta_csv)
        parametros = ParametrosWorkflow(
            x=df.loc[0, "Valor Inicial"],
            alpha_min=df.loc[0, "α_min"],
            N=int(df.loc[0, "N"]),
            alphas=df["α"].dropna().tolist()
        )
        return parametros
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo en {os.path.abspath(ruta_csv)}")
        return None
    except Exception as e:
        print(f"Error al cargar parámetros: {e}")
        return None

if __name__ == "__main__":
    # La ruta ahora es relativa al script
    ruta_csv = os.path.join(os.path.dirname(__file__), '..', 'data', 'parametros.csv')
    parametros = cargar_parametros(ruta_csv)

    if parametros:
        resultado = simular_workflow(parametros)
        print(f"Beneficio neto (z): {resultado.beneficio_neto:.2f}")

        # Guardar resultados en el mismo directorio de datos
        ruta_resultados = os.path.join(os.path.dirname(__file__), '..', 'data', 'resultados.csv')
        df_resultados = pd.DataFrame([iter.model_dump() for iter in resultado.iteraciones])
        df_resultados.to_csv(ruta_resultados, index=False)
        print(f"Resultados guardados en {ruta_resultados}")
    else:
        print("No se pudieron cargar los parámetros.")
