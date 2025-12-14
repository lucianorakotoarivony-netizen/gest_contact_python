
import psycopg2
import logging
import os
from dotenv import load_dotenv
from typing import Optional

logging.basicConfig(level=logging.INFO)
logger: logging.Logger=logging.getLogger(__name__)

class DatabaseConnection:
    def __init__(self) -> None:
        self._connection:Optional[psycopg2.extensions.connection]=None
        self._config: dict[str, str]=self.load_config()
    
    def load_config(self)  -> dict[str, str]:
        load_dotenv()
        return {
            "host": os.getenv("DB_HOST", "localhost"),
            "database": os.getenv("DB_NAME", "gest_contact"),
            "user": os.getenv("DB_USER", "postgres"),
            "password": os.getenv("DB_PASSWORD", ""),
            "port": os.getenv("DB_PORT", "5432"),
        }
    def is_connect(self) -> bool:
        """Va vérifier l'état de la connexion. Va nous dire si la connexion n'est pas None et n'est pas fermé."""
        return self._connection is not None and not self._connection.closed
    @property
    def connection(self)  -> Optional[psycopg2.extensions.connection]:
        if not self.is_connect():
            raise ConnectionError("Non connecté. Appelé connect() d'abord")
        return self._connection
    def connect(self) -> None:
        if not self.is_connect():
            try:
                self._connection=psycopg2.connect(**self._config)
                logger.info("Connexion réussi")
            except psycopg2.Error as e:
                logger.error(f"Erreur lors de la connexion : {e}")
                raise ConnectionError(f"Erreur lors de la connexion : {e}")
    def disconnect(self) -> None:
        if self.is_connect():
            self._connection.close()
        self._connection=None
    def __enter__(self) :
        if not self.is_connect():
            self.connect()
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.disconnect()
        return False


