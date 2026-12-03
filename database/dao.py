from dataclasses import dataclass
from database.DB_connect import DBConnect


@dataclass(frozen=True)
class Stazione:
    id: int
    nome: str
    localita: str
    altitudine: float
    binari: int
    attiva: int

    def __str__(self):
        return f"{self.nome} ({self.localita})"


class DAO:
    @staticmethod
    def get_all_stazioni():
        conn = DBConnect.get_connection()
        result = {}
        if conn is None:
            return result
        cursor = conn.cursor(dictionary=True)
        query = "SELECT id, nome, localita, altitudine, binari, attiva FROM stazione"
        cursor.execute(query)
        for row in cursor:
            stazione = Stazione(
                id=row["id"],
                nome=row["nome"],
                localita=row["localita"],
                altitudine=row["altitudine"],
                binari=row["binari"],
                attiva=row["attiva"],
            )
            result[stazione.id] = stazione
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_tratte_fino_anno(year: int):
        conn = DBConnect.get_connection()
        result = []
        if conn is None:
            return result
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT id, id_stazione1, id_stazione2, distanza, tipo, durata, anno
            FROM tratta
            WHERE anno <= %s
        """
        cursor.execute(query, (year,))
        for row in cursor:
            result.append((row["id_stazione1"], row["id_stazione2"]))
        cursor.close()
        conn.close()
        return result
