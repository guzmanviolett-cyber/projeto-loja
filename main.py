import mysql.connector
import os
os.system("cls")
db_configuracao = {
    "host" : "localhost",
    "user" : "root",
    "password" : "mysql",
    "database" : "loja"
}
try:
    conexao = mysql.connector.connect(**db_configuracao)
    cursor = conexao.cursor()
    print("""
            ██╗░░░░░░█████╗░░░░░░██╗░█████╗░
            ██║░░░░░██╔══██╗░░░░░██║██╔══██╗
            ██║░░░░░██║░░██║░░░░░██║███████║
            ██║░░░░░██║░░██║██╗░░██║██╔══██║
            ███████╗╚█████╔╝╚█████╔╝██║░░██║
            ╚══════╝░╚════╝░░╚════╝░╚═╝░░╚═╝""")
    print("\n")
    print("*"*25)
    print("1) ---Inserir Produto--- ")
    print("2) ---Listar Produtos---")
    print("3) ---Actualizar Produtos---")
    print("4) ---remover Produto---")
    print("5)      ---SAIR---")
    print("*"*25)
    
    while True:
        while True:
            opcao = int(input("Escolha uma Opção: "))
            if opcao<1 or opcao>5:
                print("Opção Invalida...tente novamente!")
            else:
                break
        match opcao:
            case 1:
                nome_produto = input("Qual o nome do Produto? ")
                descricao = input("Qual descriçao: ")
                preco = float(input("Qual o preço do Produto? "))
                query = f"insert into produtos(nome_produto,descricao,preco) values (%s,%s,%s)"
                cursor.execute(query,(nome_produto,descricao,preco))
                if conexao.commit()== None:
                    print("Produto gravado com Sucesso!!!")
            case 2:
                query = "select * from produtos"
                cursor.execute(query)
                produtos = cursor.fetchall()
                conexao.commit()
                for produto in produtos:
                    print(f"ID: {produto[0]} | Nome do produto: {produto[1].center(20)} | descriçao: {produto[2].center(20)} | Preço: R${produto[3]}")
            case 3:
                query = "select * from produtos"
                cursor.execute(query)
                produtos = cursor.fetchall()
                conexao.commit()
                for produto in produtos:
                    print(f"id: {produto[0]} | Nome do produto: {produto[1].center(20)} | descriçao: {produto[2].center(20)} | Preço: R${produto[3]}")
                id = int(input("Digite o Numero do Produto: "))
                nome_produto = input("Digite novamente o nome do Produto: ")
                descricao = input("Digite novamente a descriçao: ")
                preco = float(input("Digite novamente o preço do Produto: "))
                query = f"update produtos set nome_produto=%s, descricao =%s,preco=%s where id_produto=%s"
                cursor.execute(query,(nome_produto,descricao,preco,id))
                
                if conexao.commit()== None:
                    print("Produto Atualizado!")
            case 4:
                query = "select * from Produtos"
                cursor.execute(query)
                produtos = cursor.fetchall()
                conexao.commit()
                
                for produto in produtos:
                    print(f"ID: {produto[0]} | Nome_produto: {produto[1].center(20)} | descricao: {produto[2].center(20)} | preço $: {produto[3]}")
                id = int(input("Qual o ID do Produto que deseja apagar? "))
                query = "Delete from Produtos where id_produto= %s"
                cursor.execute(query,(id,)) #
                if conexao.commit()== None:
                    print("Produto Removido!")
            case 5:
                break
            


except mysql.connector.Error as erro:
    print(f"Banco de Dado com erro: {erro}")