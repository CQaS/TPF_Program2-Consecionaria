# obtenerTotalVentasPorCliente → endpoint 2 devuelve 3000000 página 8 PDF
from servicio_concesionarias import ServicioConcesionarias


class ServicioClientes:

    def obtener_total_ventas_por_cliente(self, concesionaria_id: int, cliente_id: int):
        c = ServicioConcesionarias().obtener_por_id(int(concesionaria_id))
        if not c:
            return 0

        total = 0
        for s in c.obtener_sucursales():
            for v in s.obtenerVentas():
                if v.obtenerClienteId() == int(cliente_id):
                    total += v.obtenerMonto()
        return total
