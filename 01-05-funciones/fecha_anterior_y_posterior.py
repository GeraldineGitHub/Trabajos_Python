""" Fecha anterior y posterior
Implementar una función que recibe dos enteros de 8 
dígitos con el formato aaaammdd, informar cuál de las 
dos es la anterior y cuál la posterior"""

def fecha_anterior_y_posterior(numero1, numero2):
    if numero1 < numero2:
        print(f"La fecha {numero1} es anterior a {numero2}")
        print(f"La fecha {numero2} es posterior a {numero1}")

fecha_anterior_y_posterior(20250728, 20250729)