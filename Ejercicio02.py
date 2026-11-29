# Un leaderboard guarda los totales de jugadores en un diccionario scores, que asigna cada nombre de jugador a sus puntos. Una persona nueva cuyo nombre está en player acabe de terminar con 90 puntos y aún no está en el diccionario. Guarda el nuevo total bajo ese jugador para que aparezca una entrada nueva para él/ella, usando la variable player como clave de búsqueda.

scores = {'ada': 88, 'leo': 75, 'mira': 90}
player = 'mira'

# Completa el codigo para devolver el resultado:
'''
player = 90
print(sorted(scores.items()))
'''

# Resultado esperado: [('ada', 88), ('leo', 75), ('mira', 90)]

# Hay que agregar una nueva entrada al diccionario scores usando la variable player como clave y asignarle el valor 90. La clave es que player = 90 estaria mal, porque reemplazaria el contenido de la variable player. Hay que insertar el dato dentro del diccionario con scores[player] = 90.
scores[player] = 90
print(sorted(scores.items()))
