#1. Solicitar al usuario que ingrese la edad del cliente

edad = int(input("Por favor, ingrese tu edad: "))


#2.Verificar si la edad ingresada cumple con el requisito para ingresar a la discoteca

permitido = True if edad >= 18 else False #Ternario (si se cumple true sino false)


#3. Mostrar al usuario si su cliente puede o no ingresar a la dicoteca

if permitido:
    print("¡El cliente puede ingresar a la discoteca!")
else:
    print("Lo sentimos mucho, no se puede ingresar a la discoteca siendo menor de edad")