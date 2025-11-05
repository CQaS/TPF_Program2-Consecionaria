# Clase Cliente con getters/setters página 6 PDF
class Cliente:

    def __init__(self, numero_id: int, nombres: str, apellidos: str, email: str):
        self.__numero_id = numero_id
        self.__nombres = nombres
        self.__apellidos = apellidos
        self.__email = email

    def establecerNumeroId(self, numeroId):
        self.__numero_id = numeroId

    def establecerNombres(self, nombres):
        self.__nombres = nombres

    def establecerApellidos(self, apellidos):
        self.__apellidos = apellidos

    def establecerEmail(self, email):
        self.__email = email

    def obtenerNumeroId(self):
        return self.__numero_id

    def obtenerNombres(self):
        return self.__nombres

    def obtenerApellidos(self):
        return self.__apellidos

    def obtenerEmail(self):
        return self.__email

    def __eq__(self, other):
        return isinstance(other, Cliente) and self.__numero_id == other.__numero_id

    def __str__(self):
        return f"Cliente[ID: {self.__numero_id}, {self.__nombres} {self.__apellidos}, {self.__email}]"
