"""remove position from users

Revision ID: 8ff0e7c2d781
Revises: db2f7a18f30c
Create Date: 2025-12-14 13:12:33.571342

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8ff0e7c2d781'
down_revision: Union[str, None] = 'db2f7a18f30c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.drop_column('users', 'position')

def downgrade() -> None:
    op.add_column('users', sa.Column('position', sa.String(100), nullable=True))
