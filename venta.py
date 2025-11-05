# Clase Venta con monto y cliente página 7 PDF

class Venta:
    def __init__(self, numero_id: int, fecha: str, cliente_id: int, vehiculo_id: int, monto: int):
        self.__numero_id = numero_id
        self.__fecha = fecha
        self.__cliente_id = cliente_id
        self.__vehiculo_id = vehiculo_id
        self.__monto = monto

    def establecerNumeroId(self, numero_id: int):
        self.__numero_id = numero_id

    def establecerFecha(self, fecha: str):
        self.__fecha = fecha

    def establecerClienteId(self, cliente_id: int):
        self.__cliente_id = cliente_id

    def establecerVehiculoId(self, vehiculo_id: int):
        self.__vehiculo_id = vehiculo_id

    def establecerMonto(self, monto: int):
        self.__monto = monto

    def obtenerNumeroId(self):
        return self.__numero_id

    def obtenerFecha(self):
        return self.__fecha

    def obtenerClienteId(self):
        return self.__cliente_id

    def obtenerVehiculoId(self):
        return self.__vehiculo_id

    def obtenerMonto(self):
        return self.__monto

    def __eq__(self, other):
        if isinstance(other, Venta):
            return self.__numero_id == other.__numero_id
        return False

    def __str__(self):
        return (f"Venta[ID: {self.__numero_id}, "
                f"Fecha: {self.__fecha}, "
                f"Cliente: {self.__cliente_id}, "
                f"Vehículo: {self.__vehiculo_id}, "
                f"Monto: ${self.__monto}]")
