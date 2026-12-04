from datetime import datetime

from sqlalchemy import DateTime, Integer, String, Text, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Ficha(Base):
    __tablename__ = "fichas"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nombre: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    fuente: Mapped[str | None] = mapped_column(Text)

    # Parte A (1-10): datos de la FDS
    identificacion: Mapped[str | None] = mapped_column(Text)
    clasificacion_clp: Mapped[str | None] = mapped_column(Text)
    componentes: Mapped[str | None] = mapped_column(Text)
    vias_exposicion: Mapped[str | None] = mapped_column(Text)
    valores_limite: Mapped[str | None] = mapped_column(Text)
    medidas_preventivas: Mapped[str | None] = mapped_column(Text)
    epis_recomendados: Mapped[str | None] = mapped_column(Text)
    almacenamiento: Mapped[str | None] = mapped_column(Text)
    emergencias: Mapped[str | None] = mapped_column(Text)
    residuos: Mapped[str | None] = mapped_column(Text)

    # Parte B (11-17): condiciones reales de trabajo
    cantidad: Mapped[str | None] = mapped_column(Text)
    frecuencia: Mapped[str | None] = mapped_column(Text)
    tiempo_exposicion: Mapped[str | None] = mapped_column(Text)
    trabajadores_expuestos: Mapped[str | None] = mapped_column(Text)
    sistema_trabajo: Mapped[str | None] = mapped_column(Text)
    ventilacion: Mapped[str | None] = mapped_column(Text)
    epis_utilizados: Mapped[str | None] = mapped_column(Text)

    creado: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    actualizado: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )
