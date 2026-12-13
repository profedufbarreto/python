game = {
    "nome": "Elden Ring",
    "genero": "RPG",
    "nota": 9.8
}

print(game["nome"])
print(game.get("plataforma", "PC"))

game["nota"] = 10.0
game["plataforma"] = "PS5"

for chave, valor in game.items():
    print(f"{chave}: {valor}")