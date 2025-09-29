from list import List

superheroes = List(
    [
        {"name": "Linterna Verde", "year": 1940, "comic_house": "DC", "bio": "Un héroe con un anillo de poder que le otorga habilidades increíbles."},
        {"name": "Wolverine", "year": 1974, "comic_house": "Marvel", "bio": "Un mutante con garras retráctiles y un factor de curación acelerado."},
        {"name": "Dr. Strange", "year": 1963, "comic_house": "Marvel", "bio": "El Hechicero Supremo que protege la Tierra de amenazas místicas."},
        {"name": "Capitana Marvel", "year": 1968, "comic_house": "Marvel", "bio": "Una heroína con poderes cósmicos y una armadura avanzada."},
        {"name": "Mujer Maravilla", "year": 1941, "comic_house": "DC", "bio": "Una amazona con habilidades sobrehumanas y un lazo de la verdad."},
        {"name": "Flash", "year": 1940, "comic_house": "DC", "bio": "El hombre más rápido del mundo, capaz de viajar a través del tiempo."},
        {"name": "Star Lord", "year": 1976, "comic_house": "Marvel", "bio": "Un aventurero galáctico con un traje especial y habilidades de combate."},
        {"name": "Batman", "year": 1939, "comic_house": "DC", "bio": "El Caballero Oscuro que lucha contra el crimen en Gotham con su intelecto y gadgets."},
        {"name": "Superman", "year": 1938, "comic_house": "DC", "bio": "El Hombre de Acero, un extraterrestre con poderes increíbles que protege la Tierra."},
        {"name": "Spider-Man", "year": 1962, "comic_house": "Marvel", "bio": "Un joven con habilidades arácnidas que lucha contra el crimen en Nueva York."},
        {"name": "Iron Man", "year": 1963, "comic_house": "Marvel", "bio": "Un genio multimillonario que utiliza una armadura avanzada para combatir el mal."}
    ]
)
superheroes.add_criterion("name", lambda x: x["name"])

superheroes.delete_value("Linterna Verde", "name")
print("Linterna Verde eliminado")
superheroes.show()
print()

print(f"El año de aparicion de Wolverine es: {superheroes[superheroes.search("Wolverine", "name")]["year"]}")
print()

superheroes[superheroes.search("Dr. Strange", "name")]["comic_house"]="Marvel"
print("Casa de comic de Dr. Strange cambiada a Marvel")
print()

print("Superheroes con traje o armadura en su bio:")
for hero in superheroes:
    if "traje" in hero["bio"] or "armadura" in hero["bio"]:
        print(hero["name"])
print()

print("Personajes que aparecieron antes de 1963:")
for hero in superheroes:
    if hero["year"] < 1963:
        print(f"{hero["name"]}, fecha de aparicion: {hero["year"]}")
print()

print(f"La Capitana Marvel pertenece a {superheroes[superheroes.search("Capitana Marvel", "name")]["comic_house"]} y La Mujer Maravilla a {superheroes[superheroes.search("Mujer Maravilla","name")]["comic_house"]}")
print()

print(superheroes[superheroes.search("Flash", "name")])
print(superheroes[superheroes.search("Star Lord", "name")])
print()

print("Personajes que empiezan con B, M o S:")
for hero in superheroes:
    if hero["name"][0] in ["B", "M", "S"]:
        print (hero["name"])
print()

dc=0
marvel=0
for hero in superheroes:
    if hero["comic_house"] == "DC":
        dc+=1
    elif hero["comic_house"] == "Marvel":
        marvel+=1

print(f"Cantidad de superheroes de DC: {dc}")
print(f"Cantidad de superheroes de Marvel: {marvel}")