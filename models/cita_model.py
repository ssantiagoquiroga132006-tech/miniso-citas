from models.conexion import conectar


class CitaModel:

    def __init__(self, tipo_identificacion, numero_identificacion,
                 primer_nombre, segundo_nombre, primer_apellido,
                 segundo_apellido, fecha_nacimiento, edad,
                 consultorio, fecha_cita, hora_cita, valor_cita):

        self.tipo_identificacion = tipo_identificacion
        self.numero_identificacion = numero_identificacion
        self.primer_nombre = primer_nombre
        self.segundo_nombre = segundo_nombre
        self.primer_apellido = primer_apellido
        self.segundo_apellido = segundo_apellido
        self.fecha_nacimiento = fecha_nacimiento
        self.edad = edad
        self.consultorio = consultorio
        self.fecha_cita = fecha_cita
        self.hora_cita = hora_cita
        self.valor_cita = valor_cita

    def obtener_datos(self):
        return {
            "tipo_identificacion": self.tipo_identificacion,
            "numero_identificacion": self.numero_identificacion,
            "primer_nombre": self.primer_nombre,
            "segundo_nombre": self.segundo_nombre,
            "primer_apellido": self.primer_apellido,
            "segundo_apellido": self.segundo_apellido,
            "fecha_nacimiento": self.fecha_nacimiento,
            "edad": self.edad,
            "consultorio": self.consultorio,
            "fecha_cita": self.fecha_cita,
            "hora_cita": self.hora_cita,
            "valor_cita": self.valor_cita
        }

    @staticmethod
    def obtener_citas():
        conexion = conectar()

        try:
            cursor = conexion.cursor(dictionary=True)

            try:
                cursor.execute("SELECT * FROM citas_medicas")
                return cursor.fetchall()

            finally:
                cursor.close()

        finally:
            conexion.close()

    def guardar_cita(self):
        conexion = conectar()

        try:
            cursor = conexion.cursor()

            try:
                sql = """
                    INSERT INTO citas_medicas (
                        tipo_identificacion,
                        numero_identificacion,
                        primer_nombre,
                        segundo_nombre,
                        primer_apellido,
                        segundo_apellido,
                        fecha_nacimiento,
                        edad,
                        consultorio,
                        fecha_cita,
                        hora_cita,
                        valor_cita
                    )
                    VALUES (%s, %s, %s, %s, %s, %s,
                            %s, %s, %s, %s, %s, %s)
                """

                valores = (
                    self.tipo_identificacion,
                    self.numero_identificacion,
                    self.primer_nombre,
                    self.segundo_nombre,
                    self.primer_apellido,
                    self.segundo_apellido,
                    self.fecha_nacimiento,
                    self.edad,
                    self.consultorio,
                    self.fecha_cita,
                    self.hora_cita,
                    self.valor_cita
                )

                cursor.execute(sql, valores)
                conexion.commit()

            finally:
                cursor.close()

        finally:
            conexion.close()