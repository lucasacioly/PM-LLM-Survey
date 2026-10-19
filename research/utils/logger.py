# utils/logger.py

import logging
from pathlib import Path
from typing import Optional

class ResearchLogger:
    """Classe para gerenciar logs em projetos de pesquisa.

    Permite configuração fácil com suporte a arquivo e console.
    """
    
    def __init__(self, log_dir: Path, name: str = "research_logger"):
        self.log_dir = log_dir
        self.name = name
        self.logger = logging.getLogger(name)
        
        # Limpa handlers antigos para evitar duplicação
        self.logger.handlers.clear()
        self._setup_handlers()

    def _setup_handlers(self):
        """Configura os handlers de log (arquivo e console)."""
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)-8s - %(filename)s:%(lineno)d - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )

        # Log no arquivo
        log_file = self.log_dir / f"{self.name}.log"
        self.log_dir.mkdir(parents=True, exist_ok=True)
        
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setFormatter(formatter)
        file_handler.setLevel(logging.INFO)

        # Log no console
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        console_handler.setLevel(logging.INFO)

        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
        self.logger.setLevel(logging.INFO)

    def get_logger(self) -> logging.Logger:
        """Retorna a instância do logger configurada."""
        return self.logger

    @classmethod
    def create_for_project(cls, project_dir: Path, name: str = "research_logger"):
        """Cria um logger para um projeto específico (diretório definido)."""
        return cls(project_dir / "logs", name)

def setup_simple_logger(log_dir: Path) -> logging.Logger:
    """Função utilitária simples para log rápido."""
    if not log_dir.exists():
        log_dir.mkdir(parents=True)
    
    logger = logging.getLogger("simple")
    logger.setLevel(logging.INFO)
        
    formatter = logging.Formatter("%(asctime)s - %(levelname)-8s - %(message)s")

    file_handler = logging.FileHandler(log_dir / "log.txt", encoding='utf-8')
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger