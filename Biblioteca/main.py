from model.Cliente import Cliente
from model.Bibliotecario import Bibliotecario
from model.Biblioteca import Biblioteca, NOME_SISTEMA, NOME_EMPRESA

def carregarUsuarios():
    usuarios = []
    try:
        with open("usuarios.txt", "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                if linha.strip() == "":
                    continue
                campos = linha.strip().split(";")
                if len(campos) != 5:
                    print("Linha mal formada ignorada", linha.strip())
                    continue
                codigo, nome, tipo, login, senha = campos
                if tipo == "Cliente":
                    usuarios.append(Cliente(codigo, nome, login, senha))
                else:
                    if tipo == "Bibliotecario":
                        usuarios.append(Bibliotecario(codigo, nome, login, senha))
                    else:
                        print("Tipo de usuário desconhecido.", tipo)
    except FileNotFoundError:
        print("Erro: arquivo usuarios.txt não encontrado.")
    finally:
        print("Leitura de arquivo de usuários finalizada.")
    return usuarios

def validarLogin(usuarios, login, senha):
    for usuario in usuarios:
        if usuario.getLogin() == login and usuario.getSenha() == senha:
            return usuario
    return None

def executarMenu(usuario, biblioteca):
    continuar = True
    while continuar:
        print("\n === " + NOME_SISTEMA + " | " + NOME_EMPRESA + " ===")
        usuario.exibirMenu()
        opcao = input("Escolha uma opção:")
        try:
            continuar = usuario.executarOpcao(opcao, biblioteca)
        except ValueError as erro:
            print(erro)

def principal ():
    usuarios = carregarUsuarios()
    if len(usuarios) == 0:
        print("Nenhum usuário carregado. Verifique o usuários.txt")
        return

    print("\n === " + NOME_SISTEMA + " | " + NOME_EMPRESA + " ===")

    usuario = None
    while usuario is None:
        login = input("Informe o login do usuário: ")
        senha = input("Informe a senha do usuario: ")

        usuario = validarLogin(usuarios, login, senha)
        if usuario is None:
            print("Acesso negado: Login ou senha inválidos. Tente novamente. \n")

    print("Bem Vindo(a)!, ", usuario)
    executarMenu(usuario, Biblioteca(usuarios))
    print("Até logo!")

if __name__ == "__main__":
    principal()