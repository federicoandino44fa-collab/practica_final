# Paso 0:Deinir el valor actual del euro y dolar con respecto al peso mexicano

tipo_de_cambio_eur_a_mxn = 23.70 # En caso mas realista habra que consumir informacion actualizada de una BDD o API
tipo_de_cambio_usd_a_mxn = 20.75 # En caso mas realista habra que consumir informacion actualizada de una BDD o API

# Paso 1: Solicita al usuario el tipo de conversion (Euro a mex o dolar a mex)
tipo_conversion = input("Ingrese la moneda origen para la conversion EUR/USD: ")


#Paso 2: Solicitar al ususrio el monto a convertir 

monto_a_convertir = float(input("Ingrese el monto a converti: "))

#Paso 3: Realizar la conversion utilizando el tipo decambio correspondiente
#Paso 4: Mostrar el resultado de la conversion al usuario

if tipo_conversion .upper() == "EUR":
    resultado = monto_a_convertir * tipo_de_cambio_eur_a_mxn
    print ("El resultado de la conversion de EUR a MXN es: ",resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * tipo_de_cambio_usd_a_mxn
    print ("El resultado de la conversion de USD a MXN es: ",resultado)
else:
    print("No esta disponible este tipo de conversion actualmente")