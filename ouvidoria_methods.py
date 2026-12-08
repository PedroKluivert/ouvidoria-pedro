from operacoesbd import *

def listar_reclamacoes(conexao):
    consulta = 'SELECT * FROM reclamacoes;'
    reclamacoes = listarBancoDados(conexao, consulta)

    if (len(reclamacoes) > 0):
        print("Reclamacão(ões) registrada(s):")
        for item in range(len(reclamacoes)):
            print("-", reclamacoes[item][1])

    else:
        print("Não há reclamações registradas!")

def adicioar_reclamacao(conexao):
    consulta = 'INSERT INTO reclamacoes(reclamacao) VALUES(%s);'
    nova_reclamacao = input("Digite sua reclamacão: ")
    id_novaReclamacao = insertNoBancoDados(conexao, consulta, (nova_reclamacao,))
    print("Reclamção cadastrada com sucesso. \nID da nova reclamação:", id_novaReclamacao)

def pesquisar_reclamacao(conexao):
    consulta = 'SELECT * FROM reclamacoes WHERE reclamacao LIKE %s;'
    search = input("Digite sua palavra/expressão a ser pesquisada: ")
    parametro = (f"%{search}%",)

    reclamacoes_encontradas = listarBancoDados(conexao, consulta, parametro)

    if len(reclamacoes_encontradas) > 0:
        print("Reclamações encontradas:")
        for item in range(len(reclamacoes_encontradas)):
            print(f"ID: {reclamacoes_encontradas[item][0]} - {reclamacoes_encontradas[item][1]}")

    else:
        print("Nenhuma reclamação encontrada!")

def remover_reclamacao(conexao):
    reclamacoes = listarBancoDados(conexao, 'SELECT * FROM reclamacoes;')
    id_reclamacoes = []

    for i in range(len(reclamacoes)):
        id_reclamacoes.append(reclamacoes[i][0])

    if (len(reclamacoes) > 0):
        print("Lista de Reclamacões")
        for item in range(len(reclamacoes)):
            print(f"ID: {reclamacoes[item][0]} - {reclamacoes[item][1]}")

        consulta = 'DELETE FROM reclamacoes WHERE id = %s;'
        id_reclamacaoExcluir = int(input("Digite o ID da reclamacão a ser exluída: "))

        if (id_reclamacaoExcluir in id_reclamacoes):
            excluirBancoDados(conexao, consulta, (id_reclamacaoExcluir,))
            print("Reclamção exluída com sucesso.")

        else:
            print("ID inválido.")

    else:
        print("Não há reclamação para ser excluída!")


def quantidade_reclamacoes(conexao):
    consulta = 'SELECT count(*) FROM reclamacoes;'

    quantidade = listarBancoDados(conexao, consulta)
    print("Quantidade de reclamações registradas:", quantidade[0][0])

def substituir_reclamacao(conexao):
    reclamacoes = listarBancoDados(conexao, 'SELECT * FROM reclamacoes;')
    id_reclamacoes = []

    if len(reclamacoes) > 0:
        print("Lista de Reclamacão(ões)")
        for item in range(len(reclamacoes)):
            print(f"ID: {reclamacoes[item][0]} - {reclamacoes[item][1]}")
            id_reclamacoes.append(reclamacoes[item][0])

        consulta = 'UPDATE reclamacoes SET reclamacao = %s WHERE id = %s;'
        id_reclamacao_substituir = int(input("Digite ID da reclamação a ser substituída: "))

        if id_reclamacao_substituir in id_reclamacoes:
            reclamacao_substituir = input("Digite reclamação para substituir: ")
            atualizarBancoDados(conexao, consulta, (reclamacao_substituir, id_reclamacao_substituir))
            print("Reclamação substituída com sucesso!")

        else:
            print("ID inválido!")


    else:
        print("Não há reclamações para serem substituídas.")
