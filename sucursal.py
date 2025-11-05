
# Clase Sucursal completa según diagrama página 5
from typing import List
from venta import Venta


class Sucursal:
    def __init__(self, numero_id: int, direccion: str):
        self.__numero_id = numero_id
        self.__direccion = direccion
        self.__ventas: List[Venta] = []

    def establecerNumeroId(self, numero_id: int):
        self.__numero_id = numero_id

    def establecerDireccion(self, direccion: str):
        self.__direccion = direccion

    def agregarVenta(self, venta: Venta):
        if venta not in self.__ventas:
            self.__ventas.append(venta)

    def removerVenta(self, venta: Venta):
        if venta in self.__ventas:
            self.__ventas.remove(venta)

    def obtenerNumeroId(self):
        return self.__numero_id

    def obtenerDireccion(self):
        return self.__direccion

    def obtenerVentas(self):
        return self.__ventas[:]

    def __eq__(self, other):
        if isinstance(other, Sucursal):
            return self.__numero_id == other.__numero_id
        return False

    def __str__(self):
        return (f"Sucursal[ID: {self.__numero_id}, "
                f"Dirección: {self.__direccion}, "
                f"Ventas: {len(self.__ventas)}]")
