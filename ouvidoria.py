from operacoesbd import *
from ouvidoria_methods import *

conexao = criarConexao('localhost',
                       'root',
                       '12345',
                       'ouvidoria')

print("-" * 50)
print("Canal de Ouvidoria".center(50))
print("-" * 50)

opcao = -1

print("Menu Principal".center(50))
print("""
1) Listar Reclamações
2) Adicionar Reclamação
3) Pesquisar Reclamação
4) Remover Reclamação
5) Quantidade de Reclamações
6) Substituir Reclamação
7) Sair
""")

while opcao != 7:
    opcao = int(input("Digite sua opção: "))
    print("-" * 50)

    if opcao == 1:
        listar_reclamacoes(conexao)

    elif opcao == 2:
        adicioar_reclamacao(conexao)

    elif opcao == 3:
        pesquisar_reclamacao(conexao)

    elif opcao == 4:
        remover_reclamacao(conexao)

    elif opcao == 5:
        quantidade_reclamacoes(conexao)

    elif opcao == 6:
        substituir_reclamacao(conexao)

    elif opcao != 7:
        print("Opção inválida!")
    print("-" * 50)

print("Obrigado por usar o sistema!".center(50))
print("-" * 50)

encerrarConexao(conexao)