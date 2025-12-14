
from database.connection import DatabaseConnection
from service.contactservice import ContactService
from repositories.contactrepository import ContactRepository
from validation import Validation
from validator import Validator
from ui import UI
from menu import Menu
from factory import CommandFactory,ConcreteCommandFactory
import logging

logging.basicConfig(level=logging.INFO)
logger: logging.Logger=logging.getLogger(__name__)

def main() -> None:
    try:
        with DatabaseConnection() as dbc:
            repo=ContactRepository(dbc)
            factory:CommandFactory=ConcreteCommandFactory(repo)
            validator=Validator()
            menu=Menu()
            validation=Validation(validator,menu)
            contact_service=ContactService(repo,validation,validator,factory)
            ui=UI(factory,contact_service,validator,validation,menu)
            ui.start()
    except ConnectionError as e:
        logger.error(f"Erreur lors de la connexion : {e}")
        raise ConnectionError(f"Erreur lors de la connexion: {e}")
if __name__=="__main__":
    main()
