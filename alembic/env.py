import sys
import os
from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Ensure /app is in Python path
sys.path.insert(0, "/app")

# Import Base and models
from app.models.basemodel import Base
from app.models.user import Users

print("DEBUG: Alembic env.py loaded")
print("DEBUG: Target metadata tables:", Base.metadata.tables.keys())

# Alembic Config object
config = context.config

# Function to generate the database URL
def get_database_url():
    return (
        f"mysql+pymysql://"
        f"{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@"
        f"{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/"
        f"{os.getenv('DB_DATABASE')}"
    )

# Set SQLAlchemy URL in Alembic config
config.set_main_option("sqlalchemy.url", get_database_url())

# Setup logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Target metadata
target_metadata = Base.metadata

def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online() -> None:
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()

# Run the correct mode
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
