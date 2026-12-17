# Una función de descuento minorista espera un precio numérico, pero alguien le pasó la cadena "20". Haz qye la función se detenga y avise de que el argumento es del tipo de dato incorrecto, lanzando el error adecuado para este problema con el mensaje mostrado.

# Completa el codigo para devolver el resultado:

'''
def apply_discount(price):
    if not isinstance(price, (int, float)):
        throw("El argumento debe ser un número")
    return price * 0.9

try:
    apply_discount("20")
except Exception as err:
    print(type(err).__name__)
'''

# Resultado esperado: TypeError

# Se debe lanzar un TypeError con el mensaje indicado
def apply_discount(price):
    if not isinstance(price, (int, float)):
        raise TypeError("El argumento debe ser un número")
    return price * 0.9

try:
    apply_discount("20")
except Exception as err:
    print(type(err).__name__)
    