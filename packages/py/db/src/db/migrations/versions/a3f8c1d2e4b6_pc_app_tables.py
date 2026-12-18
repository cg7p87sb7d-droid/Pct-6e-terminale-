"""pc app tables

Revision ID: a3f8c1d2e4b6
Revises:
Create Date: 2026-12-18

"""

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "a3f8c1d2e4b6"
down_revision = None
branch_labels = "pc_app"
depends_on = None


def upgrade() -> None:
    op.create_table(
        "pc_content",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("level", sa.VARCHAR(), nullable=False),
        sa.Column("chapter", sa.VARCHAR(), nullable=False),
        sa.Column("kind", sa.VARCHAR(), nullable=False),
        sa.Column("title", sa.VARCHAR(), nullable=False),
        sa.Column("body", sa.VARCHAR(), nullable=False),
        sa.Column("answer", sa.VARCHAR(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_pc_content_level"), "pc_content", ["level"], unique=False)
    op.create_index(op.f("ix_pc_content_kind"), "pc_content", ["kind"], unique=False)

    op.create_table(
        "pc_access_code",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("code", sa.VARCHAR(), nullable=False),
        sa.Column("label", sa.VARCHAR(), nullable=False),
        sa.Column("duration_days", sa.Integer(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("activated_at", sa.DateTime(), nullable=True),
        sa.Column("expires_at", sa.DateTime(), nullable=True),
        sa.Column("revoked", sa.Boolean(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("code"),
    )
    op.create_index(op.f("ix_pc_access_code_code"), "pc_access_code", ["code"], unique=False)

    op.create_table(
        "pc_solve",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("source", sa.VARCHAR(), nullable=False),
        sa.Column("question", sa.VARCHAR(), nullable=True),
        sa.Column("resolution", sa.VARCHAR(), nullable=False),
        sa.Column("code", sa.VARCHAR(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_pc_solve_code"), "pc_solve", ["code"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_pc_solve_code"), table_name="pc_solve")
    op.drop_table("pc_solve")
    op.drop_index(op.f("ix_pc_access_code_code"), table_name="pc_access_code")
    op.drop_table("pc_access_code")
    op.drop_index(op.f("ix_pc_content_kind"), table_name="pc_content")
    op.drop_index(op.f("ix_pc_content_level"), table_name="pc_content")
    op.drop_table("pc_content")
