from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class FichaBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    fuente: str | None = None
    identificacion: str | None = None
    clasificacion_clp: str | None = None
    componentes: str | None = None
    vias_exposicion: str | None = None
    valores_limite: str | None = None
    medidas_preventivas: str | None = None
    epis_recomendados: str | None = None
    almacenamiento: str | None = None
    emergencias: str | None = None
    residuos: str | None = None
    cantidad: str | None = None
    frecuencia: str | None = None
    tiempo_exposicion: str | None = None
    trabajadores_expuestos: str | None = None
    sistema_trabajo: str | None = None
    ventilacion: str | None = None
    epis_utilizados: str | None = None


class FichaAlta(FichaBase):
    nombre: str = Field(min_length=1, max_length=255)


class FichaCambio(FichaBase):
    nombre: str | None = Field(default=None, min_length=1, max_length=255)


class FichaSalida(FichaAlta):
    model_config = ConfigDict(from_attributes=True)

    id: int
    creado: datetime
    actualizado: datetime
