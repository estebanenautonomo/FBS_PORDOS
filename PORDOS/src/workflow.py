from .modelos import ParametrosWorkflow, Iteracion, ResultadoWorkflow

def simular_workflow(parametros: ParametrosWorkflow) -> ResultadoWorkflow:
    """
    Simula el workflow de módulos concatenados.

    Args:
        parametros: Objeto ParametrosWorkflow validado con Pydantic.

    Returns:
        ResultadoWorkflow: Resultado validado con Pydantic.
    """
    x_inicial = parametros.x
    y = x_inicial
    iteraciones = []
    
    for i, alpha in enumerate(parametros.alphas[:parametros.N]):
        y_anterior = y
        y *= alpha
        decision = "continuar" if alpha > parametros.alpha_min else "detener"
        beneficio = y - y_anterior

        iteracion = Iteracion(
            i=i + 1,
            x=y_anterior,
            alpha=alpha,
            y=y,
            decision=decision,
            beneficio=beneficio
        )
        iteraciones.append(iteracion)

        if decision == "detener":
            break

    beneficio_neto = y - x_inicial

    return ResultadoWorkflow(
        beneficio_neto=beneficio_neto,
        iteraciones=iteraciones
    )
