def obter_dados_usuario():
    nome = input("Qual e o seu nome: ")
    profissao = input("Qual a sua profissao: ")

    return nome, profissao

def verificar_permissao(nivel):
    if nivel >= 2:
        return True
    return False