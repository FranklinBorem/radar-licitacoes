"""Acesso aos usuarios no banco."""
from sqlalchemy import select

from radar.dominio import Usuario  # ajuste se a classe estiver em outro arquivo
from radar.infra.banco import SessaoLocal


class RepositorioUsuarios:
    def buscar_por_email(self, email: str) -> Usuario | None:
        with SessaoLocal() as sessao:
            return sessao.scalar(select(Usuario).where(Usuario.email == email))

    def buscar_por_id(self, usuario_id: int) -> Usuario | None:
        with SessaoLocal() as sessao:
            return sessao.get(Usuario, usuario_id)

    def criar(self, nome: str, email: str, senha_hash: str) -> Usuario:
        with SessaoLocal() as sessao:
            usuario = Usuario(nome=nome, email=email, senha_hash=senha_hash)
            sessao.add(usuario)
            sessao.commit()
            return usuario