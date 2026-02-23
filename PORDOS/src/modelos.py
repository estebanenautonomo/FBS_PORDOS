from pydantic import BaseModel, Field
from typing import List, Annotated

class ParametrosWorkflow(BaseModel):
    """Parámetros de entrada para el workflow."""
    x: float = Field(..., gt=0, description="Valor inicial de x")
    alpha_min: float = Field(..., ge=0, le=1, description="Valor mínimo de α aceptable")
    N: int = Field(..., gt=0, description="Número de iteraciones")
    alphas: Annotated[List[float], Field(min_length=1)]  # Lista de α con al menos 1 elemento

class Iteracion(BaseModel):
    """Resultados de una iteración del workflow."""
    i: int
    x: float
    alpha: float
    y: float
    decision: str
    beneficio: float

class ResultadoWorkflow(BaseModel):
    """Resultados finales del workflow."""
    beneficio_neto: float
    iteraciones: list[Iteracion]
