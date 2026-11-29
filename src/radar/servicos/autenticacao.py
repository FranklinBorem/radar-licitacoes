"""Regras de cadastro e login."""
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from sqlalchemy.exc import IntegrityError

from radar.repositorios.usuarios import RepositorioUsuarios

EMAIL_REPETIDO = "Este e-mail já está cadastrado."


class ErroAutenticacao(Exception):
    """Erro com mensagem pronta para mostrar ao usuário."""


class ServicoAutenticacao:
    def __init__(self, repositorio: RepositorioUsuarios | None = None):
        self.repositorio = repositorio or RepositorioUsuarios()
        self.hasher = PasswordHasher()

    def cadastrar(self, nome: str, email: str, senha: str):
        email = email.strip().lower()
        if not 8 <= len(senha) <= 128:
            raise ErroAutenticacao("A senha deve ter de 8 a 128 caracteres.")
        if not nome.strip():
            raise ErroAutenticacao("Informe o nome.")
        if self.repositorio.buscar_por_email(email):
            raise ErroAutenticacao(EMAIL_REPETIDO)
        try:
            return self.repositorio.criar(nome.strip(), email, self.hasher.hash(senha))
        except IntegrityError:
            raise ErroAutenticacao(EMAIL_REPETIDO)

    def entrar(self, email: str, senha: str):
        usuario = self.repositorio.buscar_por_email(email.strip().lower())
        try:
            if usuario is None:
                raise VerifyMismatchError
            self.hasher.verify(usuario.senha_hash, senha)
        except VerifyMismatchError:
            # mensagem igual nos dois casos, para ninguém descobrir quais e-mails existem
            raise ErroAutenticacao("E-mail ou senha incorretos.")
        return usuario