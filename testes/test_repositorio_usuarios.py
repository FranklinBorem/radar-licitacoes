import pytest
from sqlalchemy import create_engine
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import sessionmaker

import radar.repositorios.usuarios as modulo_usuarios
from radar.dominio import Usuario
from radar.repositorios.usuarios import RepositorioUsuarios


@pytest.fixture
def repositorio_sqlite(monkeypatch):
    motor = create_engine("sqlite:///:memory:")
    Usuario.__table__.create(bind=motor)
    sessao_teste = sessionmaker(bind=motor, expire_on_commit=False)
    monkeypatch.setattr(modulo_usuarios, "SessaoLocal", sessao_teste)
    yield RepositorioUsuarios()
    motor.dispose()


def test_modelo_usuario_corresponde_a_tabela_da_migration():
    assert Usuario.__tablename__ == "usuario"
    assert set(Usuario.__table__.columns.keys()) == {
        "id",
        "nome",
        "email",
        "senha_hash",
        "criado_em",
    }


def test_criar_e_buscar_usuario_por_id_e_email(repositorio_sqlite):
    criado = repositorio_sqlite.criar("Ana Paula", "ana@exemplo.com", "hash-seguro")

    assert criado.id is not None
    assert criado.criado_em is not None

    por_id = repositorio_sqlite.buscar_por_id(criado.id)
    assert por_id is not None
    assert por_id.nome == "Ana Paula"
    assert por_id.email == "ana@exemplo.com"

    por_email = repositorio_sqlite.buscar_por_email("ana@exemplo.com")
    assert por_email is not None
    assert por_email.id == criado.id


def test_buscar_inexistente_retorna_none(repositorio_sqlite):
    assert repositorio_sqlite.buscar_por_id(999) is None
    assert repositorio_sqlite.buscar_por_email("ninguem@exemplo.com") is None


def test_criar_email_duplicado_levanta_integrity_error(repositorio_sqlite):
    repositorio_sqlite.criar("Ana", "ana@exemplo.com", "hash-1")

    with pytest.raises(IntegrityError):
        repositorio_sqlite.criar("Outra Ana", "ana@exemplo.com", "hash-2")
