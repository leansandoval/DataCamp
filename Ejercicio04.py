# Un índice de búsqueda almacena etiquetas de palabras clave de calidad variada en la lista tags, y el equipo quiere eliminar las de poco valor en lugar de reescribirlas. El predicado is_long ya decide, por etiqueta, si vale la pena conservarla, y el resultado deberia permanecer sin evaluar hasta que algo lo consuma. Completa la llamda para que is_long determine que etiquetas permanece.

# Completa el codigo para devolver el resultado:

tags = ['aragorn', 'frodo', 'legolas', 'samwise', 'gimli']

'''
is_long = lambda tag: len(tag) >= 7
selected = write code here (is_long, tags)
print(sorted(list(selected)))
'''

# Resultado esperado: ['aragorn', 'legolas', 'samwise']

# La función es porque:
# * Recibe un predicado(is_long)
# * Recibe un iterable (tags)
# * Devuelve un iterador perezoso (lazy), que se evalua cuando se consume, junto como describe el enunciado.
is_long = lambda tag: len(tag) >= 7
selected = filter(is_long, tags)
print(sorted(list(selected)))