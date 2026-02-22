import pytest
from src.modelos import ParametrosWorkflow, ResultadoIteracion, ResultadoWorkflow

def test_parametros_workflow_validos():
    parametros = ParametrosWorkflow(
        x=10000,
        alpha_min=1.1,
        N=3,
        alphas=[1.2, 1.3, 0.9]
    )
    assert parametros.x == 10000
    assert parametros.alpha_min == 1.1
    assert parametros.N == 3
    assert parametros.alphas == [1.2, 1.3, 0.9]

def test_parametros_workflow_invalidos():
    with pytest.raises(ValueError):
        ParametrosWorkflow(x=-10000, alpha_min=1.1, N=3, alphas=[1.2])
    with pytest.raises(ValueError):
        ParametrosWorkflow(x=10000, alpha_min=0, N=3, alphas=[1.2])
    with pytest.raises(ValueError):
        ParametrosWorkflow(x=10000, alpha_min=1.1, N=0, alphas=[1.2])
    with pytest.raises(ValueError):
        ParametrosWorkflow(x=10000, alpha_min=1.1, N=3, alphas=[])
