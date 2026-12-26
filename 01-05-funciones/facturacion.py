""" Facturación
Se tiene una tabla que detalla la facturación emitida por un comercio durante el período de un mes, 
con el siguiente formato: nroFactura (número entero de 8 dígitos), día (número entero entre 1 y 31, importe
 (número real), codCliente (alfanumérico, 5 caracteres). Los datos no necesariamente están ordenados y puede 
 haber más de una factura emitida en un mismo día. Finaliza cuando se ingrese un nroFactura igual a cero. 
 Se pide:

Total facturado por día, sólo para aquellos días en los que hubo facturación
Día de mayor facturación (será único) y monto total facturado ese día"""

def facturacion():

    facturacion_dia = {}

    nro_factura = int(input("Ingrese número de factura: "))

    while nro_factura != 0:

        dia = int(input("Ingrese día: "))
        importe = float(input("Ingrese importe: "))
        cod_cliente = input("Ingrese código de cliente: ")

        if dia in facturacion_dia:
            facturacion_dia[dia] += importe
        else:
            facturacion_dia[dia] = importe

        nro_factura = int(input("Ingrese número de factura: "))

    print("Total facturado por día:")

    for dia in facturacion_dia:
        print(f"Día {dia}: ${facturacion_dia[dia]:.2f}")

    mayor_facturacion = 0
    dia_mayor = 0

    for dia in facturacion_dia:
        if facturacion_dia[dia] > mayor_facturacion:
            mayor_facturacion = facturacion_dia[dia]
            dia_mayor = dia

    print(f"Día de mayor facturación: {dia_mayor}")
    print(f"Monto total: ${mayor_facturacion:.2f}")


facturacion()