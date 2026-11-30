from models.conexion import conectar


class ValorCitaModel:

    def __init__(self, edad_minima, edad_maxima, valor):
        self.edad_minima = edad_minima
        self.edad_maxima = edad_maxima
        self.valor = valor

    def obtener_datos(self):
        return {
            "edad_minima": self.edad_minima,
            "edad_maxima": self.edad_maxima,
            "valor": self.valor
        }

    @staticmethod
    def obtener_valor(edad):
        conexion = conectar()

        try:
            cursor = conexion.cursor(dictionary=True)

            try:
                sql = """
                    SELECT valor
                    FROM valores_citas
                    WHERE %s BETWEEN edad_minima AND edad_maxima
                """

                cursor.execute(sql, (edad,))
                resultado = cursor.fetchone()

                if resultado:
                    return resultado["valor"]

                return None

            finally:
                cursor.close()

        finally:
            conexion.close()