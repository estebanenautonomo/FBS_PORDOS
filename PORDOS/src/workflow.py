# /scripts/workflow.py
import pandas as pd

import os

ruta_parametros = os.path.abspath("../data/parametros.csv")
print(f"Ruta absoluta: {ruta_parametros}")
print(f"¿Existe el archivo? {os.path.exists(ruta_parametros)}")


def simular_workflow(x, alphas, alpha_min, N):
    """
    Simula el workflow de módulos concatenados.

    Args:
        x (float): Valor inicial.
        alphas (list): Lista de factores α.
        alpha_min (float): Umbral mínimo para α.
        N (int): Máximo de módulos.

    Returns:
        pd.DataFrame: DataFrame con los resultados de cada iteración.
        float: Beneficio neto (z).
    """
    resultados = []
    y = x
    z = 0
    modulos_usados = 0

    for i, alpha in enumerate(alphas[:N]):
        y *= alpha
        es_ganador = alpha > alpha_min and y > 0
        estado = "Ganador" if es_ganador else "Perdedor"

        resultados.append({
            "Iteración": i + 1,
            "Valor Inicial": x,
            "α": alpha,
            "Valor Actual": y,
            "Estado": estado,
            "Beneficio": None,
            "Módulos Usados": None
        })

        if not es_ganador:
            z = y - x
            modulos_usados = i + 1
            resultados[-1]["Beneficio"] = z
            resultados[-1]["Módulos Usados"] = modulos_usados
            break

    else:
        z = y - x
        modulos_usados = N
        resultados[-1]["Beneficio"] = z
        resultados[-1]["Módulos Usados"] = modulos_usados

    return pd.DataFrame(resultados), z

# Ejemplo de uso:
if __name__ == "__main__":
    # Cargar parámetros desde CSV
    parametros = pd.read_csv("../data/parametros.csv")
    x = parametros.loc[0, "Valor Inicial"]
    alpha_min = parametros.loc[0, "α_min"]
    N = int(parametros.loc[0, "N"])
    alphas = parametros["α"].dropna().tolist()

    # Ejecutar simulación
    df_resultados, z = simular_workflow(x, alphas, alpha_min, N)
    print(f"Beneficio neto (z): {z:.2f}")

    # Guardar resultados
    df_resultados.to_csv("../data/resultados.csv", index=False)

import numpy as np

def simular_multiple(x, alpha_min, N, simulaciones=1000):
    resultados = []
    for _ in range(simulaciones):
        alphas = np.random.uniform(0.8, 1.6, N).tolist()  # α aleatorios entre 0.8 y 1.6
        _, z = simular_workflow(x, alphas, alpha_min, N)
        resultados.append(z)
    return resultados



from typing import Tuple, List
from .modelos import ParametrosWorkflow, ResultadoIteracion, ResultadoWorkflow

def simular_workflow_v2(parametros: ParametrosWorkflow) -> ResultadoWorkflow:
    """
    Simula el workflow de módulos concatenados.

    Args:
        parametros: Objeto ParametrosWorkflow validado con Pydantic.

    Returns:
        ResultadoWorkflow: Resultado validado con Pydantic.
    """
    x = parametros.x
    alpha_min = parametros.alpha_min
    N = parametros.N
    alphas = parametros.alphas

    resultados = []
    y = x
    z = 0
    modulos_usados = 0

    for i, alpha in enumerate(alphas[:N]):
        y *= alpha
        es_ganador = alpha > alpha_min and y > 0
        estado = "Ganador" if es_ganador else "Perdedor"

        iteracion = ResultadoIteracion(
            iteracion=i + 1,
            valor_inicial=x,
            alpha=alpha,
            valor_actual=y,
            estado=estado,
            beneficio=None,
            modulos_usados=None
        )
        resultados.append(iteracion)

        if not es_ganador:
            z = y - x
            modulos_usados = i + 1
            resultados[-1].beneficio = z
            resultados[-1].modulos_usados = modulos_usados
            break
    else:
        z = y - x
        modulos_usados = N
        resultados[-1].beneficio = z
        resultados[-1].modulos_usados = modulos_usados

    return ResultadoWorkflow(
        iteraciones=resultados,
        beneficio_neto=z
    )



# import gspread
# from oauth2client.service_account import ServiceAccountCredentials
# Code propuesto por Antigravity
# Autenticación
# scope = [
#     "https://www.googleapis.com/auth/spreadsheets",
#     "https://www.googleapis.com/auth/drive"
# ]
# creds = ServiceAccountCredentials.from_json_keyfile_name(
#     "../data/credentials.json", scope
# )
# client = gspread.authorize(creds)

# # Abrir spreadsheet y hoja
# spreadsheet = client.open("PORDOS")
# sheet = spreadsheet.worksheet("Resultados")

# # Convertir DataFrame a valores de lista
# values = df_resultados.values.tolist()

# # Escribir en Google Sheets
# sheet.update('A2', values)

import gspread
from oauth2client.service_account import ServiceAccountCredentials

def conectar_google_sheets():
    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
    creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
    client = gspread.authorize(creds)
    return client.open("Nombre de tu Hoja de Cálculo").sheet1

def actualizar_google_sheets(df):
    sheet = conectar_google_sheets()
    sheet.clear()
    sheet.update([df.columns.values.tolist()] + df.values.tolist())

