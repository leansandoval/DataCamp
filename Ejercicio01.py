# Una utilidad de logging une fragmentos de mensaje en una sola línea separada por espacios, pero la cantidad de fragmentos varía en cada llamada: a veces dos, a veces una docena. La firma actual rechaza cualquier llamada que pase mas de un fragmento. Cambia el parámetro para que una sola llamada pueda aceptar cualquier número de fragmentos posicionales separados.

# Completa el codigo para devolver el resultado:
'''
def join_words(parts):
    return " ".join(parts)

print(join_words("deploy", "step", "complete"))
'''

# Resultado esperado: deploy step complete

# Como la consigna dice que debe aceptar cualquier número de fragmentos posicionales, por lo que hay que usar *args en la definición de la función. Esto permite que la función agrupe una cantidad variable de argumentos en una tupla.
#  
def join_words(*parts):
    return " ".join(parts)

print(join_words("deploy", "step", "complete"))
