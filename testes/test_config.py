import pytest
from pydantic import ValidationError

from radar.config import CHAVE_DEV, Configuracoes


def test_chave_de_desenvolvimento_vale_em_desenvolvimento():
    config = Configuracoes(ambiente="desenvolvimento", _env_file=None)
    assert config.secret_key == CHAVE_DEV


def test_producao_recusa_a_chave_de_desenvolvimento():
    with pytest.raises(ValidationError):
        Configuracoes(ambiente="producao", secret_key=CHAVE_DEV, _env_file=None)


def test_producao_aceita_chave_propria():
    config = Configuracoes(ambiente="producao", secret_key="outra-chave", _env_file=None)
    assert config.ambiente == "producao"