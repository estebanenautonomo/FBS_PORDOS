import pytest
from src.modelos import ParametrosWorkflow

@pytest.fixture
def parametros_validos():
    return ParametrosWorkflow(
        x=10000,
        alpha_min=1.1,
        N=3,
        alphas=[1.2, 1.3, 0.9, 1.5]
    )

@pytest.fixture
def parametros_invalidos():
    return {
        "x": -10000,  # Inválido
        "alpha_min": 0,  # Inválido
        "N": 0,  # Inválido
        "alphas": []
    }
