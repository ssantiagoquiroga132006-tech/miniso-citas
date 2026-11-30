from models.valor_cita_model import ValorCitaModel


class ValorCitaController:

    @staticmethod
    def obtener_valor(edad):
        return ValorCitaModel.obtener_valor(edad)