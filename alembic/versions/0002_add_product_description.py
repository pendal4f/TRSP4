from __future__ import annotations

from alembic import op
import sqlalchemy as sa

revision = "0002_add_product_description"
down_revision = "0001_create_products"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # SQLite requires a default when adding NOT NULL column for existing rows.
    op.add_column(
        "products",
        sa.Column(
            "description",
            sa.String(length=1000),
            nullable=False,
            server_default="",
        ),
    )
    op.alter_column("products", "description", server_default=None)


def downgrade() -> None:
    op.drop_column("products", "description")

