#ejemplo simple de python 

def saludar (nombre):
    """funcion que saluda al usuario"""
    return f"¡Hola {nombre}! bienvenido al mundo de python"

#ejemplo uso de la funcion 
print(saludar("estudiante"))

#ejemplo lista bucle 
numeros=[1,2,3,4,5]
print ("lista de numeros")
for num in numeros:
    print(f"-{num}al cuadrado es {num**2}")

    #ejemplo condicional 
    edad =20 
    if edad >= 18:
        print ("eres mayor de edad")

    else:
        print ("eres mmenor de edad")