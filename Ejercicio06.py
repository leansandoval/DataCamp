# Un filtro de buzón debe marcar cualquier mensaje cuyo cuerpo contenga una referencia de pedido como ORD7 o ORD42, es decir, las letras ORD seguidas de uno o más dígitos. Un cuerpo de mensaje está en message. Recorre el cuerpo para buscar este patrón en cualquier parte y captura la referencia coincidente.

# Completa el código para devolver el resultado:

'''
import re
message = "Thanks, your order ORD42 has shipped."
pattern = r"ORD\d+"
result = re._____(pattern, message)
print(result.group())
'''

# Resultado esperado: ORD42

# Aca se debe usar la función de expresiones regurales que busca la primera coincidencia en cualquier parte de la cadena y devuelve un objeto Match sobre el que luego se llama a group() para obtener la cadena coincidente.

import re
message = "Thanks, your order ORD42 has shipped."
pattern = r"ORD\d+"
result = re.search(pattern, message)
print(result.group())
