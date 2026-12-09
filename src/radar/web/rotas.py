"""Rotas (enderecos) do site."""
import hashlib
import hmac
import time
from pathlib import Path
from typing import Annotated
from urllib.parse import parse_qs

from fastapi import APIRouter, Depends, HTTPException, Request, Response
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from radar.config import configuracoes
from radar.dominio import Usuario
from radar.repositorios.contratacoes import RepositorioContratacoes
from radar.repositorios.usuarios import RepositorioUsuarios
from radar.servicos.autenticacao import ErroAutenticacao, ServicoAutenticacao

templates = Jinja2Templates(directory=Path(__file__).parent / "templates")
roteador = APIRouter()
repositorio = RepositorioContratacoes()
repositorio_usuarios = RepositorioUsuarios()
servico_autenticacao = ServicoAutenticacao(repositorio_usuarios)

POR_PAGINA = 20
NOME_COOKIE_SESSAO = "radar_sessao"
DURACAO_SESSAO_SEGUNDOS = 60 * 60 * 24 * 7


def _assinar_valor(carga: str) -> str:
    return hmac.new(
        configuracoes.secret_key.encode("utf-8"),
        carga.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()


def assinar_sessao(usuario_id: int, duracao: int = DURACAO_SESSAO_SEGUNDOS) -> str:
    """Gera token de sessao assinado com a chave secreta da aplicacao."""
    expira_em = int(time.time()) + duracao
    carga = f"{usuario_id}.{expira_em}"
    return f"{carga}.{_assinar_valor(carga)}"


def verificar_sessao(token: str | None) -> int | None:
    """Valida a assinatura e validade do token de sessao e retorna o id do usuario."""
    if not token:
        return None
    partes = token.split(".")
    if len(partes) != 3:
        return None
    id_texto, expira_texto, assinatura = partes
    carga = f"{id_texto}.{expira_texto}"
    if not hmac.compare_digest(assinatura, _assinar_valor(carga)):
        return None
    try:
        usuario_id = int(id_texto)
        expira_em = int(expira_texto)
    except ValueError:
        return None
    if expira_em < int(time.time()):
        return None
    return usuario_id


def _definir_cookie_sessao(resposta: Response, usuario_id: int) -> None:
    resposta.set_cookie(
        key=NOME_COOKIE_SESSAO,
        value=assinar_sessao(usuario_id),
        max_age=DURACAO_SESSAO_SEGUNDOS,
        httponly=True,
        samesite="lax",
        secure=configuracoes.ambiente == "producao",
    )


async def _ler_formulario(request: Request) -> dict[str, str]:
    corpo = (await request.body()).decode("utf-8")
    dados = parse_qs(corpo, keep_blank_values=True)
    return {chave: valores[0] for chave, valores in dados.items()}


def obter_usuario_logado(request: Request) -> Usuario | None:
    """Retorna o usuario autenticado pelo cookie de sessao, ou None."""
    usuario_id = verificar_sessao(request.cookies.get(NOME_COOKIE_SESSAO))
    if usuario_id is None:
        return None
    return repositorio_usuarios.buscar_por_id(usuario_id)


UsuarioLogado = Annotated[Usuario | None, Depends(obter_usuario_logado)]


@roteador.get("/", response_class=HTMLResponse)
def inicio(request: Request, usuario: UsuarioLogado):
    return templates.TemplateResponse(request, "index.html", {"usuario": usuario})


@roteador.get("/cadastro", response_class=HTMLResponse)
def formulario_cadastro(request: Request, usuario: UsuarioLogado):
    if usuario is not None:
        return RedirectResponse("/", status_code=303)
    return templates.TemplateResponse(
        request,
        "cadastro.html",
        {"usuario": None, "erro": None, "nome": "", "email": ""},
    )


@roteador.post("/cadastro", response_class=HTMLResponse)
async def cadastrar_usuario(request: Request):
    dados = await _ler_formulario(request)
    nome = dados.get("nome", "")
    email = dados.get("email", "")
    senha = dados.get("senha", "")

    if not email.strip():
        return templates.TemplateResponse(
            request,
            "cadastro.html",
            {"usuario": None, "erro": "Informe o e-mail.", "nome": nome, "email": email},
            status_code=400,
        )

    try:
        usuario = servico_autenticacao.cadastrar(nome, email, senha)
    except ErroAutenticacao as erro:
        return templates.TemplateResponse(
            request,
            "cadastro.html",
            {"usuario": None, "erro": str(erro), "nome": nome, "email": email},
            status_code=400,
        )

    resposta = RedirectResponse("/", status_code=303)
    _definir_cookie_sessao(resposta, usuario.id)
    return resposta


@roteador.get("/entrar", response_class=HTMLResponse)
def formulario_entrar(request: Request, usuario: UsuarioLogado):
    if usuario is not None:
        return RedirectResponse("/", status_code=303)
    return templates.TemplateResponse(
        request,
        "entrar.html",
        {"usuario": None, "erro": None, "email": ""},
    )


@roteador.post("/entrar", response_class=HTMLResponse)
async def entrar_usuario(request: Request):
    dados = await _ler_formulario(request)
    email = dados.get("email", "")
    senha = dados.get("senha", "")

    try:
        usuario = servico_autenticacao.entrar(email, senha)
    except ErroAutenticacao as erro:
        return templates.TemplateResponse(
            request,
            "entrar.html",
            {"usuario": None, "erro": str(erro), "email": email},
            status_code=401,
        )

    resposta = RedirectResponse("/", status_code=303)
    _definir_cookie_sessao(resposta, usuario.id)
    return resposta


@roteador.post("/sair")
def sair_usuario():
    resposta = RedirectResponse("/", status_code=303)
    resposta.delete_cookie(
        key=NOME_COOKIE_SESSAO,
        httponly=True,
        samesite="lax",
    )
    return resposta


@roteador.get("/saude")
def saude():
    """Usado para conferir se o sistema esta no ar."""
    return {"status": "ok"}


@roteador.get("/api/contratacoes")
def listar(texto: str | None = None, municipio: str | None = None,
           modalidade: int | None = None, abertas: bool = False, pagina: int = 1):
    pagina = max(pagina, 1)
    return repositorio.buscar(texto, municipio, modalidade, abertas,
                              POR_PAGINA, (pagina - 1) * POR_PAGINA)


@roteador.get("/api/contratacoes/detalhe")
def detalhe(numero: str):
    # o número do PNCP tem "/", então vai como parâmetro e não no caminho
    compra = repositorio.obter(numero)
    if compra is None:
        raise HTTPException(status_code=404, detail="Compra não encontrada")
    return compra
