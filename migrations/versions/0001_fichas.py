"""Tabla fichas

Revision ID: 0001
Revises:
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None

CAMPOS_TEXTO = [
    "identificacion", "clasificacion_clp", "componentes", "vias_exposicion",
    "valores_limite", "medidas_preventivas", "epis_recomendados", "almacenamiento",
    "emergencias", "residuos",
    "cantidad", "frecuencia", "tiempo_exposicion", "trabajadores_expuestos",
    "sistema_trabajo", "ventilacion", "epis_utilizados",
]


def upgrade() -> None:
    op.create_table(
        "fichas",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nombre", sa.String(255), nullable=False),
        sa.Column("fuente", sa.Text()),
        *[sa.Column(c, sa.Text()) for c in CAMPOS_TEXTO],
        sa.Column("creado", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("actualizado", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )
    op.create_index("ix_fichas_nombre", "fichas", ["nombre"])


def downgrade() -> None:
    op.drop_index("ix_fichas_nombre", table_name="fichas")
    op.drop_table("fichas")
