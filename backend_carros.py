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
    
    if not carro:
        print("ID não encontrado.")
        con.close()
        return
    
    print(f"Editando '{carro['marca']} {carro['modelo']}' (pressione Enter para menter o atual)")
    marca = input(f"Nova marca [{carro['marca']}]: ").strip() or carro["marca"]
    modelo = input(f"Novo modelo [{carro['modelo']}]: ").strip() or carro["modelo"]
    
    ano_str = input(f"Novo ano [{carro['ano']}]: ").strip()
    ano = int(ano_str) if ano_str else carro["ano"]
    
    preco_str = input(f"Novo preço [{carro['preco']}]: ").strip()
    preco = float(preco_str) if preco_str else carro["preco"]
    
    con.execute(
        "UPDATE carros SET marca = ?, modelo = ?, ano = ?, preco = ? WHERE id = ?",
        (marca, modelo, ano, preco, id_carro)
    )
    con.commit()
    con.close()
    print("Cadastro do veículo atualizado com sucesso!")
    
def excluir():
    listar()
    id_carro = int(input("\nDigite o ID do carro para excluir: ").strip())
    
    con = conectar()
    cursor = con.execute("DELETE FROM carros WHERE id = ?", (id_carro))
    con.commit()
    con.close()
    
    if cursor.rowcount > 0:
        print("Veículo removido do banco!")
    else:
        print("ID não encontrado.")
        
criar_tabela()

while True:
    print("\n1 - Cadastrar | 2 - Listar | 3 - Buscar | 4 - Editar | 5 - Excluir | 6 - Sair")
    opcao = input("Opção: ").strip()
    
    if opcao == "1":
        cadastrar()
    elif opcao == "2":
        listar()
    elif opcao == "3":
        buscar()
    elif opcao == "4":
        editar()
    elif opcao == "5":
        excluir()
    elif opcao == "6":
        print("Encerrando..")
        break
    else:
        print("Opção inválida!")