import pytest
from sqlalchemy.exc import IntegrityError

from radar.dominio import Usuario
from radar.servicos.autenticacao import (
    EMAIL_REPETIDO,
    ErroAutenticacao,
    ServicoAutenticacao,
)


class RepositorioMemoria:
    def __init__(self, erro_integridade: bool = False):
        self.usuarios: list[Usuario] = []
        self.erro_integridade = erro_integridade

    def buscar_por_email(self, email: str) -> Usuario | None:
        return next((u for u in self.usuarios if u.email == email), None)

    def buscar_por_id(self, usuario_id: int) -> Usuario | None:
        return next((u for u in self.usuarios if u.id == usuario_id), None)

    def criar(self, nome: str, email: str, senha_hash: str) -> Usuario:
        if self.erro_integridade:
            raise IntegrityError("INSERT", {}, Exception("duplicate key"))
        usuario = Usuario(
            id=len(self.usuarios) + 1,
            nome=nome,
            email=email,
            senha_hash=senha_hash,
        )
        self.usuarios.append(usuario)
        return usuario


def test_cadastrar_normaliza_dados_e_gera_hash_argon2():
    servico = ServicoAutenticacao(RepositorioMemoria())

    usuario = servico.cadastrar("  Maria Silva  ", "  Maria@Empresa.COM.BR ", "segredo123")

    assert usuario.id == 1
    assert usuario.nome == "Maria Silva"
    assert usuario.email == "maria@empresa.com.br"
    assert usuario.senha_hash != "segredo123"
    assert usuario.senha_hash.startswith("$argon2")


def test_cadastrar_recusa_senha_fora_do_limite():
    servico = ServicoAutenticacao(RepositorioMemoria())

    with pytest.raises(ErroAutenticacao, match="8 a 128"):
        servico.cadastrar("Maria", "maria@exemplo.com", "1234567")

    with pytest.raises(ErroAutenticacao, match="8 a 128"):
        servico.cadastrar("Maria", "maria@exemplo.com", "a" * 129)


def test_cadastrar_recusa_nome_vazio():
    servico = ServicoAutenticacao(RepositorioMemoria())

    with pytest.raises(ErroAutenticacao, match="Informe o nome"):
        servico.cadastrar("   ", "maria@exemplo.com", "segredo123")


def test_cadastrar_recusa_email_repetido():
    servico = ServicoAutenticacao(RepositorioMemoria())
    servico.cadastrar("Maria", "maria@exemplo.com", "segredo123")

    with pytest.raises(ErroAutenticacao, match=EMAIL_REPETIDO):
        servico.cadastrar("Outra Maria", "MARIA@exemplo.com", "outrasenha1")


def test_cadastrar_trata_integrity_error_como_email_repetido():
    servico = ServicoAutenticacao(RepositorioMemoria(erro_integridade=True))

    with pytest.raises(ErroAutenticacao, match=EMAIL_REPETIDO):
        servico.cadastrar("Maria", "maria@exemplo.com", "segredo123")


def test_entrar_com_credenciais_validas():
    servico = ServicoAutenticacao(RepositorioMemoria())
    cadastrado = servico.cadastrar("Joao", "joao@exemplo.com", "minhasenha1")

    autenticado = servico.entrar("  JOAO@exemplo.com ", "minhasenha1")

    assert autenticado.id == cadastrado.id


def test_entrar_recusa_email_inexistente_ou_senha_incorreta():
    servico = ServicoAutenticacao(RepositorioMemoria())
    servico.cadastrar("Joao", "joao@exemplo.com", "minhasenha1")

    with pytest.raises(ErroAutenticacao, match="E-mail ou senha incorretos."):
        servico.entrar("naoexiste@exemplo.com", "minhasenha1")

    with pytest.raises(ErroAutenticacao, match="E-mail ou senha incorretos."):
        servico.entrar("joao@exemplo.com", "senha-errada")
