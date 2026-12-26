""" Pizzeria
La pizzería Napoli ofrece pizzas vegetarianas y no vegetarianas a sus clientes. Los ingredientes para 
cada tipo de pizza aparecen a continuación

Ingredientes vegetarianos: Pimiento y tofu.
Ingredientes no vegetarianos: Peperoni, Jamón y Salmón.
Escribir un programa que pregunte al usuario si quiere una pizza vegetariana o no, y en función de 
su respuesta le muestre un menú con los ingredientes disponibles para que elija. Solo se puede eligir 
un ingrediente además de la mozzarella y el tomate que están en todas la pizzas. Al final se debe 
mostrar por pantalla si la pizza elegida es vegetariana o no y todos los ingredientes que lleva"""

tipo_de_pizza = input("¿Desea una pizza vegetariana o no?: (SI/NO) ")

if tipo_de_pizza.lower() == "si":
   print("Ingredientes disponibles: ")
   print("1 - Pimiento")
   print("2 - Tofu")

   ingrediente = input("Elija un ingrediente: ")
   print("Pizza vegetariana")
   print("Ingredientes: mozzarella, tomate y", ingrediente)
else:
   print("Ingredientes disponibles:")
   print("1 - Peperoni")
   print("2 - Jamón")
   print("3 - Salmón")
   ingrediente = input("Elija un ingrediente: ")
   print("Pizza no vegetariana")
   print("Ingredientes: mozzarella, tomate y", ingrediente)