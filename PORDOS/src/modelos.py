from pydantic import BaseModel, validator, conlist
from typing import List, Optional

class ParametrosWorkflow(BaseModel):
    """Modelo para validar los parámetros de entrada."""
    x: float
    alpha_min: float
    N: int
    alphas: conlist(float, min_items=1)  # Lista de α con al menos 1 elemento

    @validator("N")
    def validar_N(cls, v):
        if v <= 0:
            raise ValueError("N debe ser mayor que 0")
        return v

    @validator("alpha_min")
    def validar_alpha_min(cls, v):
        if v <= 0:
            raise ValueError("alpha_min debe ser mayor que 0")
        return v

class ResultadoIteracion(BaseModel):
    """Modelo para validar los resultados de cada iteración."""
    iteracion: int
    valor_inicial: float
    alpha: float
    valor_actual: float
    estado: str
    beneficio: Optional[float]
    modulos_usados: Optional[int]

class ResultadoWorkflow(BaseModel):
    """Modelo para validar el resultado final del workflow."""
    iteraciones: List[ResultadoIteracion]
    beneficio_neto: float
