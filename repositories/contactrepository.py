
from database.connection import DatabaseConnection
from psycopg2 import sql
import logging, traceback
from typing import List,Tuple,Optional

logging.basicConfig(level=logging.INFO)
logger: logging.Logger=logging.getLogger(__name__)

class ContactRepository:
    def __init__(self, dbc:DatabaseConnection) -> None:
        self.dbc: DatabaseConnection=dbc
    def setup_database(self) -> None:
        logger.debug(f"🔄 setup_database() appelé depuis: {traceback.extract_stack()[-2].name}")
        try:
            with self.dbc.connection.cursor() as cur:
                with open("sql/script_sql.sql","r") as file:
                    sql_file: str=file.read()
                    cur.execute(sql_file)
                    logger.info("Table initialisé une fois")
        except FileNotFoundError as e:
            logger.error(f"Fichier absent : {e}")
            self.dbc.connection.rollback()
            raise FileNotFoundError(f"Fichier absent : {e}")
    def has_contact(self)-> bool:
        try:
            with self.dbc.connection.cursor() as cur:
                cur.execute("SELECT 1 FROM CONTACT;")
                if cur.fetchone():
                    return True
                else:
                    return False
        except Exception as e :
            logger.error(f"Erreur : {e}")
            self.dbc.connection.rollback()
            return False
    def add_new_contact(self, name:str, phone:str) -> None:
        try:
            with self.dbc.connection.cursor() as cur:
                if not name:
                    name="inconnu(e)"
                cur.execute("INSERT INTO CONTACT(NAME,PHONE) VALUES (%s,%s);", (name,phone))
                self.dbc.connection.commit()
                logger.info("Contact ajouté avec succès")
        except Exception as e:
            logger.error(f"Problème lors de l'ajout de contact : {e}")
            self.dbc.connection.rollback()
    def find_all(self)  -> Optional[List[Tuple[int, str, str]]]:
        try:
            with self.dbc.connection.cursor() as cur:
                cur.execute("SELECT * FROM CONTACT ORDER BY ID;")
                return cur.fetchall()
        except Exception as e:
            logger.error(f"Erreur lors de la recherche : {e}")
    def delete_all_contact(self) -> None:
        try:
            with self.dbc.connection.cursor() as cur:
                cur.execute("TRUNCATE TABLE CONTACT;")
                self.dbc.connection.commit()
                logger.info("Contact supprimé avec succès")
        except Exception as e:
            logger.error(f"Erreur de la suppression de tous les contacts {e}")
    def get_id_contact(self) -> Optional[set[int]]:
        try:
            with self.dbc.connection.cursor() as cur:
                cur.execute("SELECT ID FROM CONTACT;")
                id_set: Optional[set[int]]={row[0] for row in cur.fetchall()}
                return id_set
        except Exception as e:
            logger.error(f"Erreur lors de la récupération des nombre de contacts : {e}")
    def edit_contact_name_by_id(self,id:int,name:str) -> None:
        try:
            with self.dbc.connection.cursor() as cur:
                cur.execute("UPDATE CONTACT SET NAME=%s WHERE ID=%s;",(name,id))
                self.dbc.connection.commit()
                logger.info("Nom modifié avec succès")
        except Exception as e:
            logger.error(f"Erreur lors de l'édition : {e}")
            self.dbc.connection.rollback()
    def show_contact(self) -> None:
        contacts:Optional[List[Tuple[int,str,str]]]=self.find_all()
        if not contacts:
            print("Vous n'avez aucun contact")
        else:
            for contact in contacts:
                id:int=contact[0]
                name:str=contact[1]
                phone:str=contact[2]
                print(f"id={id}, name={name}, phone={phone}")
    def delete_contact_by_id(self, id:int) -> None:
        try:
            with self.dbc.connection.cursor() as cur:
                cur.execute("DELETE FROM CONTACT WHERE ID=%s;",(id,))
                self.dbc.connection.commit()
                logger.info("Conctact supprimé")
        except Exception as e:
            logger.error(f"Erreur lors de la suppression : {e}")
            self.dbc.connection.rollback()



