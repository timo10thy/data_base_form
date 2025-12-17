"""create users table

Revision ID: 4f0ca274e277
Revises: 
Create Date: 2025-12-14 10:58:12.152070

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4f0ca274e277'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.drop_column('users', 'position')

def downgrade() -> None:
    op.add_column('users', sa.Column('position', sa.String(100), nullable=True))
