# obtenerVehiculosPorSucursalYEstado → endpoint 3 filtra estado_id=1 página 8 PDF
import servicio_concesionarias


class ServicioVehiculos:

    def obtener_vehiculos_por_sucursal_y_estado(self, concesionaria_id, sucursal_id, estado_id):

        servicio = servicio_concesionarias.ServicioConcesionarias()
        concesionaria = servicio.obtener_por_id(concesionaria_id)

        if concesionaria is None:
            return []

        sucursal_id = int(sucursal_id)
        estado_id = int(estado_id)

        sucursal_encontrada = None
        for sucursal in concesionaria.obtener_sucursales():
            if sucursal.obtenerNumeroId() == sucursal_id:
                sucursal_encontrada = sucursal
                break

        if sucursal_encontrada is None:
            return []

        vehiculos_filtrados = []
        for vehiculo in concesionaria.obtener_vehiculos():
            if (vehiculo.obtener_sucursal_id() == sucursal_id and vehiculo.obtener_estado_id() == estado_id):
                vehiculos_filtrados.append(vehiculo)

        return vehiculos_filtrados
