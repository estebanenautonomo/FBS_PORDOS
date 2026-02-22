import pytest
from src.workflow import simular_workflow
from src.modelos import ResultadoWorkflow

def test_simular_workflow_escenario_ganador_parcial(parametros_validos):
    resultado = simular_workflow(parametros_validos)
    assert isinstance(resultado, ResultadoWorkflow)
    assert len(resultado.iteraciones) == 3  # Debe terminar en la iteración 3 (α=0.9)
    assert resultado.beneficio_neto == 4040.0  # 14040 - 10000
    assert resultado.iteraciones[-1].estado == "Perdedor"
    assert resultado.iteraciones[-1].modulos_usados == 3

def test_simular_workflow_escenario_ganador_completo():
    parametros = ParametrosWorkflow(
        x=10000,
        alpha_min=1.1,
        N=4,
        alphas=[1.2, 1.3, 1.5, 1.4]  # Todos ganadores
    )
    resultado = simular_workflow(parametros)
    assert len(resultado.iteraciones) == 4
    assert resultado.beneficio_neto == pytest.approx(32760.0)  # 10000 * 1.2 * 1.3 * 1.5 * 1.4 - 10000
    assert resultado.iteraciones[-1].estado == "Ganador"

def test_simular_workflow_escenario_perdedor_inicial():
    parametros = ParametrosWorkflow(
        x=10000,
        alpha_min=1.1,
        N=3,
        alphas=[0.9, 1.2, 1.3]  # Primer α perdedor
    )
    resultado = simular_workflow(parametros)
    assert len(resultado.iteraciones) == 1
    assert resultado.beneficio_neto == -1000.0  # 9000 - 10000
    assert resultado.iteraciones[-1].estado == "Perdedor"
