"""remove position from users

Revision ID: 108c0a0e0192
Revises: 8ff0e7c2d781
Create Date: 2025-12-14 14:25:55.312782

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '108c0a0e0192'
down_revision: Union[str, None] = '8ff0e7c2d781'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.drop_column('users', 'position')

def downgrade() -> None:
    op.add_column('users', sa.Column('position', sa.String(100), nullable=True))


