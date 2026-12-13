import sqlite3

BANCO = "carros.db"

def conectar():
    con = sqlite3.connect(BANCO)
    con.row_factory = sqlite3.Row
    return con

def criar_tabela():
    con = conectar()
    con.execute("""
        CREATE TABLE IF NOT EXISTS carros(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            marca TEXT NOT NULL,
            modelo TEXT NOT NULL,
            ano INTEGER NOT NULL,
            preco REAL NOT NULL
        )
""")
    con.commit()
    con.close()
    
def cadastrar():
    marca = input("Marca (ex: Toyota, Ford, VW): ").strip()
    modelo = input("Modelo (ex: Corolla, Ranger, Golf): ").strip()
    ano = int(input("Ano: ").strip())
    preco = float(input("Preço (R$): ").strip())
    
    con = conectar()
    con.execute(
        "INSERT INTO carros (marca, modelo, ano, preco) VALUES (?, ?, ?, ?)",
        (marca, modelo, ano, preco)
    )
    con.commit()
    con.close()
    print(f"Veículo '{marca} {modelo}' salvo no banco de dados!")
    
def listar():
    con = conectar()
    carros = con.execute("SELECT * FROM carros ORDER BY ano DESC, modelo ASC").fetchall()
    con.close()
    
    print("\n=== ESTOQUE DE CARROS ===")
    if not carros:
        print("Nenhum carro cadastrado.")
        return
    
    for c in carros:
        print(f"[{c['id']}] {c['marca']} {c['modelo']} ({c['ano']}) - R$ {c['preco']:,.2f}")
        
def buscar():
    termo = input("Buscar por marca ou modelo").strip()
    con = conectar()
    carros = con.execute(
        "SELECT * FROM carros WHERE LIKE ? OR modelo LIKE ? ORDER BY ano DESC",
        (f"%{termo}%", f"%{termo}%")
    ).fetchall()
    con.close()
    
    print(f"\n=== RESULTADOS PARA '{termo}' ===")
    if not carros:
        print("Nenhum veículo encontrado.")
        return
    
    for c in carros:
        print(f"[{c['id']}] {c['marca']} {c['modelo']} ({c['ano']}) - R$ {c['preco']:,.2f}")
        
def editar():
    listar()
    id_carro = int(input("\nDigite o ID do carro para editar: ").strip())
    
    con = conectar()
    carro = con.execute("SELECT * FROM carros WHERE id = ?", (id_carro,)).fetchall()