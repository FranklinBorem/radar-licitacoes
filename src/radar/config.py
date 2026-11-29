"""Configuracoes do sistema, lidas do arquivo .env ou de variaveis de ambiente."""
from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

CHAVE_DEV = "Uom6pLnlugn0_VyuxXzaOxADp_Fr8Chz3BR5Vxz6WAlTBWBIFSv1r8Eagb09kMoZ"


class Configuracoes(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql+psycopg://radar:radar@localhost:5434/radar"
    ambiente: str = "desenvolvimento"
    secret_key: str = CHAVE_DEV

    @model_validator(mode="after")
    def exigir_chave_propria_em_producao(self):
        """Em producao, a chave de desenvolvimento nao vale (qualquer um a conhece)."""
        if self.ambiente == "producao" and self.secret_key == CHAVE_DEV:
            raise ValueError("Defina a variavel SECRET_KEY em producao.")
        return self


configuracoes = Configuracoes()