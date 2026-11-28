from database.DB_connect import DBConnect
from model.banca import Banca
from model.bonifico import Bonifico
from model.collegamento import Collegamento
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_all_filiali():
        """restituisce tutte le filiali nel database"""
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print(" Errore di connessione al database")
            return None
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT *
                    FROM filiale """
        try:
            cursor.execute(query)
            for row in cursor:
                result[row["id"]] = (Filiale(**row))
        except Exception as e:
            print(f"Errore durante la query get_all_filiali: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()
        return result

    @staticmethod
    def get_bonifici():
        """restituisce tutti i bonifici effettuati"""
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print(" Errore di connessione al database")
            return None
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT *
                FROM bonifico """
        try:
            cursor.execute(query)
            for row in cursor:
                result.append(Bonifico(**row))
        except Exception as e:
            print(f"Errore durante la query get_bonifici: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()
        return result

    @staticmethod
    def get_banche():
        """restituisce tutte le banche"""
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print(" Errore di connessione al database")
            return None
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT *
                FROM banca """
        try:
            cursor.execute(query)
            for row in cursor:
                result.append(Banca(**row))
        except Exception as e:
            print(f"Errore durante la query get_banche: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()
        return result

    @staticmethod
    def get_all_collegamenti():
        """restituisce i collegamenti tra coppie di filiali,
        aggregando i bonifici nelle due direzioni e
        calcolando l'importo totale e il numero di bonifici"""
        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("Errore di connessione al database")
            return None

        cursor = cnx.cursor(dictionary=True)

        query = """
                   SELECT
                       LEAST(id_filiale_origine, id_filiale_destinazione) AS f1,
                       GREATEST(id_filiale_origine, id_filiale_destinazione) AS f2,
                       SUM(importo) AS importo_totale,
                       COUNT(*) AS n_bonifici
                   FROM bonifico
                   WHERE id_filiale_origine <> id_filiale_destinazione
                   GROUP BY f1, f2
               """

        try:
            cursor.execute(query)

            for row in cursor:
                result.append(Collegamento(**row))

        except Exception as e:
            print(f"Errore durante la query get_all_collegamenti: {e}")
            result = None

        finally:
            cursor.close()
            cnx.close()

        return result


