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