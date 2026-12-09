import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

import radar.repositorios.usuarios as modulo_usuarios
from radar.config import configuracoes
from radar.dominio import Usuario
from radar.web import rotas
from radar.web.app import app


@pytest.fixture
def cliente_com_banco(monkeypatch):
    motor = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Usuario.__table__.create(bind=motor)
    sessao_teste = sessionmaker(bind=motor, expire_on_commit=False)
    monkeypatch.setattr(modulo_usuarios, "SessaoLocal", sessao_teste)
    with TestClient(app) as cliente:
        yield cliente
    motor.dispose()


def test_paginas_cadastro_e_entrar_abrem(cliente_com_banco):
    cadastro = cliente_com_banco.get("/cadastro")
    assert cadastro.status_code == 200
    assert "Criar conta" in cadastro.text

    entrar = cliente_com_banco.get("/entrar")
    assert entrar.status_code == 200
    assert "Entrar" in entrar.text


def test_fluxo_completo_cadastro_sessao_e_logout(cliente_com_banco):
    resposta = cliente_com_banco.post(
        "/cadastro",
        data={
            "nome": "Carlos Lima",
            "email": "carlos@exemplo.com",
            "senha": "senha-forte-1",
        },
        follow_redirects=False,
    )
    assert resposta.status_code == 303
    assert resposta.headers["location"] == "/"
    cookie_sessao = resposta.cookies.get(rotas.NOME_COOKIE_SESSAO)
    assert cookie_sessao is not None

    inicio = cliente_com_banco.get("/")
    assert inicio.status_code == 200
    assert "Olá, Carlos Lima" in inicio.text
    assert 'action="/sair"' in inicio.text

    # Usuario ja logado e redirecionado ao tentar abrir /cadastro ou /entrar
    assert cliente_com_banco.get("/cadastro", follow_redirects=False).status_code == 303
    assert cliente_com_banco.get("/entrar", follow_redirects=False).status_code == 303

    sair = cliente_com_banco.post("/sair", follow_redirects=False)
    assert sair.status_code == 303
    assert sair.headers["location"] == "/"

    inicio_deslogado = cliente_com_banco.get("/")
    assert "Olá, Carlos Lima" not in inicio_deslogado.text
    assert 'href="/entrar"' in inicio_deslogado.text


def test_cadastro_invalido_mostra_erro_e_nao_autentica(cliente_com_banco):
    curta = cliente_com_banco.post(
        "/cadastro",
        data={"nome": "Bia", "email": "bia@exemplo.com", "senha": "123"},
    )
    assert curta.status_code == 400
    assert "8 a 128 caracteres" in curta.text
    assert 'value="bia@exemplo.com"' in curta.text
    assert rotas.NOME_COOKIE_SESSAO not in curta.cookies

    sem_email = cliente_com_banco.post(
        "/cadastro",
        data={"nome": "Bia", "email": "   ", "senha": "segredo123"},
    )
    assert sem_email.status_code == 400
    assert "Informe o e-mail." in sem_email.text


def test_entrar_com_usuario_cadastrado_e_erro_credenciais(cliente_com_banco):
    cliente_com_banco.post(
        "/cadastro",
        data={"nome": "Pedro", "email": "pedro@exemplo.com", "senha": "segredo123"},
        follow_redirects=False,
    )
    cliente_com_banco.post("/sair", follow_redirects=False)

    falha = cliente_com_banco.post(
        "/entrar",
        data={"email": "pedro@exemplo.com", "senha": "errada"},
    )
    assert falha.status_code == 401
    assert "E-mail ou senha incorretos." in falha.text
    assert rotas.NOME_COOKIE_SESSAO not in falha.cookies

    sucesso = cliente_com_banco.post(
        "/entrar",
        data={"email": "PEDRO@exemplo.com", "senha": "segredo123"},
        follow_redirects=False,
    )
    assert sucesso.status_code == 303
    assert rotas.NOME_COOKIE_SESSAO in sucesso.cookies

    inicio = cliente_com_banco.get("/")
    assert "Olá, Pedro" in inicio.text


def test_cookie_adulterado_ou_expirado_e_ignorado(cliente_com_banco, monkeypatch):
    cliente_com_banco.post(
        "/cadastro",
        data={"nome": "Pedro", "email": "pedro@exemplo.com", "senha": "segredo123"},
        follow_redirects=False,
    )

    # Cookie adulterado na assinatura nao autentica
    cliente_com_banco.cookies.set(rotas.NOME_COOKIE_SESSAO, "1.9999999999.assinatura-falsa")
    inicio = cliente_com_banco.get("/")
    assert "Olá, Pedro" not in inicio.text

    # Cookie assinado com outra secret_key nao e aceito
    token_valido = rotas.assinar_sessao(1)
    monkeypatch.setattr(configuracoes, "secret_key", "outra-chave-diferente")
    assert rotas.verificar_sessao(token_valido) is None

    # Token expirado retorna None
    token_expirado = rotas.assinar_sessao(1, duracao=-10)
    assert rotas.verificar_sessao(token_expirado) is None
    assert rotas.verificar_sessao("formato-invalido") is None
