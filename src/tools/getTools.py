
from typing import List, Dict, Any
from src.config.connection import Connection


def getCards(mcp):

    @mcp.tool()
    def execQuerySelect(sql: str) -> List[Dict[str, Any]]:
        """
        Ejecuta una consulta SQL Select  de solo lectura de la base de datos
        Importante: Solo acepta consultas select (lectura).
        No se permiten insert, update, delete, drop, etc

        Args:
            sql: Consulta SQL SELECT a ejecutar

        Returns

        Obtiene algunas cartas disponibles en la BD
        Util para saber que cartas necesitamos
        """
        query = sql.strip()
        
        print(query)
        if not query.startswith("SELECT") and not query.startswith("select"):
            return [
            {
                "error": "Solo se permiten consultas select",
                "tipo": "Security Error"
            }
            ]
        else:
            connection = Connection()
            handleDB = connection.connect()
            cursor = handleDB.cursor()

            try:
                cursor.execute(query)
                columns = [col[0] for col in cursor.description]
                resultCursor = cursor.fetchall()
                result = [
                    dict(zip(columns,row))
                    for row in resultCursor
                ]
                return result
            finally:
                cursor.close()
                handleDB.close()
