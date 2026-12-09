"""Configuracao do Alembic (controle das mudancas nas tabelas do banco)."""
from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

from radar.config import configuracoes
from radar.dominio import Usuario
from radar.infra.banco import Base

# Referencia explicita aos modelos ORM para o Alembic incluir as tabelas em Base.metadata.
_modelos = (Usuario,)

config = context.config
config.set_main_option("sqlalchemy.url", configuracoes.database_url.replace("%", "%%"))

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    context.configure(
        url=config.get_main_option("sqlalchemy.url"),
        target_metadata=target_metadata,
        literal_binds=True,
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


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
