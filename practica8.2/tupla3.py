from collections import namedtuple

planeta = namedtuple("planeta", ["nombre", "numero"])

mercurio = planeta("Mercurio", 1)
venus = planeta("Venus", 2)
tierra = planeta("Tierra", 3)
marte = planeta("Marte", 4)
jupiter = planeta("Jupiter", 5)
saturno = planeta("Saturno", 6)
urano = planeta("Urano", 7)
neptuno = planeta("Neptuno", 8)

print(mercurio.nombre)
print(mercurio.numero)
print(venus[0])
print(venus[1])

print("Campos de la tupla: {}".format(tierra._fields))