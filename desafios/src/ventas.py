""" Defina una clase Venta con los atributos adecuados y un método para calcular el monto total 
de la venta.
Lea todas las líneas del archivo ventas.txt, cree una lista de objetos Venta y los almacene en memoria.
Procese la lista para obtener:
El total general de ventas.
El producto más vendido (por cantidad).
El total vendido por cada vendedor (en pesos).
Escriba un nuevo archivo resumen_ventas.txt con la siguiente información formateada:
Total de ventas: $xxxxx.xx
Producto más vendido: <descripcion> (cantidad: N)
Totales por vendedor:
    - Camila: $xxxx.xx
    - Lucas: $xxxx.xx
    - ... """

class Venta:
    def __init__(self, codigo_producto, descripcion, categoria, precio_unitario, cantidad_vendida, vendedor):
        self._codigo_producto = codigo_producto
        self._descripcion = descripcion 
        self._categoria = categoria
        self._precio_unitario = precio_unitario
        self._cantidad_vendida = cantidad_vendida
        self._vendedor = vendedor

    def montoTotal(self):
        return self._precio_unitario * self._cantidad_vendida

    def __repr__(self) -> str:
        return f"{self._descripcion} , {self.montoTotal()}"

class GestionVenta:
    def __init__(self):
        self.venta: list[Venta] = []

    def leer_archivo(self, archivo):
        with open(archivo, "r") as ai:
            for i in ai:
                datos = i.strip().split(",")
                codigo_producto = datos[0]
                descripcion = datos[1]
                categoria = datos[2]
                precio_unitario = float(datos[3])
                cantidad_vendida = int(datos[4])
                vendedor = datos[5]
                venta = Venta(codigo_producto, descripcion, categoria, precio_unitario, cantidad_vendida, vendedor)
                self.venta.append(venta)
        

    def mostrar_ventas(self):
        for v in self.venta:
            print(v)        
            
    def total_ventas(self) -> float:
        total = 0
        for ve in self.venta:
            total += ve.montoTotal()
        return total

    def cantidades_por_producto(self):
        cantidades = {}
        for ventas in self.venta:
            codigo = ventas._codigo_producto
            cantidad = ventas._cantidad_vendida 
            if codigo not in cantidades:
                cantidades[codigo] = cantidad
            else:
                cantidades[codigo] = cantidades[codigo] + cantidad
        return cantidades

    
    def producto_mas_vendido(self):
     aux = self.cantidades_por_producto()

     max_cantidad_vendida = list(aux.values())[0]
     for codigo, cantidad in aux.items():
         if cantidad > max_cantidad_vendida:
             max_cantidad_vendida = cantidad
             mas_vendido = []
             for codigo, cantidad in aux.items():
                 if cantidad == max_cantidad_vendida:
                     mas_vendido.append((codigo, cantidad))
                     return mas_vendido


    def total_vendido_por_cada_vendedor_en_pesos(self):
        ventas_vendedor = {}
        for ventas in self.venta:
            vendedor = ventas._vendedor
            monto = ventas.montoTotal()
            if vendedor not in ventas_vendedor:
                ventas_vendedor[vendedor] = monto
            else:
                ventas_vendedor[vendedor] = ventas_vendedor[vendedor] + monto
        return ventas_vendedor
    
    
    def escribir_resumen(self, archivo):
        with open(archivo, "w") as arch:
            arch.write(f"Total de ventas: ${self.total_ventas():.2f}\n")

            arch.write(f"Producto más vendido: {self.producto_mas_vendido()}\n")

            arch.write("Totales por vendedor:\n")

            vendedores = self.total_vendido_por_cada_vendedor_en_pesos()

            for vendedor, monto in vendedores.items():
                arch.write(f"    - {vendedor}: ${monto:.2f}\n")

def main():
    gestion = GestionVenta()
    gestion.leer_archivo("ventas.txt")
    gestion.mostrar_ventas()
    print("Total de ventas:", gestion.total_ventas())
    print("Cantidades por producto:", gestion.cantidades_por_producto())
    print("Producto más vendido:", gestion.producto_mas_vendido())
    print(
        "Totales por vendedor:",
        gestion.total_vendido_por_cada_vendedor_en_pesos()
    )

    gestion.escribir_resumen("resumen_ventas.txt")


if __name__ == "__main__":
    main()
                    

