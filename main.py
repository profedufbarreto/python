catalogo = [
    {"nome": "Valorant", "nota": 8.5},
    {"nome": "Minecraft", "nota": 9.5},
    {"nome": "EA FC", "nota": 7.0}
]

print(catalogo[1]["nome"])

for jogo in catalogo:
    print(f"{jogo['nome']} - Nota: {jogo}['nota]")