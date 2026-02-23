# PORDOS/src/workflow.py
import pandas as pd
from typing import Tuple, List
from .modelos import ParametrosWorkflow, ResultadoIteracion, ResultadoWorkflow

def simular_workflow(parametros: ParametrosWorkflow) -> ResultadoWorkflow:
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
