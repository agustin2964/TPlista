from list import List

jedis = List([
    {"name": "Luke Skywalker","masters": ["Obi-Wan Kenobi", "Yoda"],"lightsaber_colors": ["green", "blue"],"species": "Human"},
    {"name": "Yoda","masters": ["N'Kata Del Gormo"],"lightsaber_colors": ["green"],"species": "Unknown"},
    {"name": "Obi-Wan Kenobi","masters": ["Qui-Gon Jinn"],"lightsaber_colors": ["blue"],"species": "Human"},
    {"name": "Anakin Skywalker","masters": ["Obi-Wan Kenobi"],"lightsaber_colors": ["blue", "red"],"species": "Human"},
    {"name": "Mace Windu","masters": ["Cyslin Myr"],"lightsaber_colors": ["purple"],"species": "Human"},
    {"name": "Ahsoka Tano","masters": ["Anakin Skywalker"],"lightsaber_colors": ["green", "blue", "white"],"species": "Togruta"},
    {"name": "Qui-Gon Jinn","masters": ["Dooku"],"lightsaber_colors": ["green"],"species": "Human"},
    {"name": "Rey","masters": ["Leia Organa", "Luke Skywalker"],"lightsaber_colors": ["blue", "yellow"],"species": "Human"},
    {"name": "Kit Fisto","masters": ["Yoda"],"lightsaber_colors": ["green"],"species": "Nautolan"},
    {"name": "Aayla Secura","masters": ["Quinlan Vos"],"lightsaber_colors": ["blue"],"species": "Twi'lek"},
    {"name": "Depa Billaba","masters": ["Mace Windu"],"lightsaber_colors": ["blue"],"species": "Human"}
])
jedis.add_criterion("name", lambda x: x["name"])

print("Ordenado por nombre:")
jedis.sort_by_criterion("name")
jedis.show()
print()
print("Ordenado por especie:")
jedis.add_criterion("species", lambda x: x["species"])
jedis.sort_by_criterion("species")
jedis.show()
print()

print(jedis[jedis.search("Ahsoka Tano", "name")])
print(jedis[jedis.search("Kit Fisto", "name")])
print()

print("Padawans de Yoda y Luke:")
for jedi in jedis:
    if "Yoda" in jedi["masters"] or "Luke Skywalker" in jedi["masters"]:
        print(jedi["name"])
print()

print("jedis Humanos o Twi'lek:")
for jedi in jedis:
    if jedi["species"] in ["Human","Twi'lek"]:
        print(jedi["name"])
print()

print("jedis que empeizan con A:")
for jedi in jedis:
    if jedi["name"][0] == "A":
        print(jedi["name"])
print()

print("jedis con mas de un color de sable:")
for jedi in jedis:
    if len(jedi["lightsaber_colors"]) > 1:
        print(jedi["name"])
print()

print("jedis con sable amarillo o violeta:")
for jedi in jedis:
    if any(color in ["yellow","purple"] for color in jedi["lightsaber_colors"]):
        print(f"{jedi["name"]}: {jedi["lightsaber_colors"]}")
print()

print("padawans de Qui-Gon Jinn o Mace Windu:")
for jedi in jedis:
    if any(maestro in ["Qui-Gon Jinn","Mace Windu"] for maestro in jedi["masters"]):
        print(jedi["name"])