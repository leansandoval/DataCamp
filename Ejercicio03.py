# Un reporting pipeline va lento y un ingeniero quiere que cada función decorada informe cuánto tardó. El decorador timed imprime los segundos transcurridos, pero quien llama debe seguir recibiendo lo que devolvía la función original. Completa la línea de timed para que quien llama reciba ese resultado.

# Completa el codigo para devolver el resultado:

import time

'''
def timed(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = # write code here
        print("Elapsed: ", round(time.perf_counter() - start, 1))
        return result
    return wrapper

@timed

def summarize(values):
    return sum(values)

print(summarize([3, 4, 5]))'''

# Resultado esperado:
# Elapsed: 0.0
# 12

# En este caso, la línea faltante deber llamar a la función original decorada y guardar el resultado para devolverlo despues. La clave es que func(*args, **kwargs) ejecuta la función original con cualquier cantidad de argumentos posicionales y nombrados, preservando su resultado para retornarlo después.
def timed(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print("Elapsed: ", round(time.perf_counter() - start, 1))
        return result
    return wrapper

@timed

def summarize(values):
    return sum(values)

print(summarize([3, 4, 5]))