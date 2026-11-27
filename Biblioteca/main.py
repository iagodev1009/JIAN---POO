from rich.console import Console
from rich.panel import Panel

from model.Cliente import Cliente
from model.Bibliotecario import Bibliotecario
from model.Biblioteca import Biblioteca, NOME_SISTEMA, NOME_EMPRESA

# O rich desenha molduras, tabelas e cores no console
console = Console(highlight=False)


def carregarUsuarios():
    # Lê o usuarios.txt e devolve uma lista de Cliente/Bibliotecario
    # Formato de cada linha: codigo;nome;tipo;login;senha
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
    # Devolve o usuário se login e senha conferem; senão, None
    for usuario in usuarios:
        if usuario.getLogin() == login and usuario.getSenha() == senha:
            return usuario
    return None


def executarMenu(usuario, biblioteca):
    # Polimorfismo: o mesmo código serve para Cliente e Bibliotecario,
    # cada um mostra o seu menu e trata as suas opções
    continuar = True
    while continuar:
        console.rule("[bold cyan]" + NOME_SISTEMA + " | " + NOME_EMPRESA)
        usuario.exibirMenu()
        opcao = console.input("[bold]Escolha uma opção:[/bold] ")
        try:
            continuar = usuario.executarOpcao(opcao, biblioteca)
        except ValueError as erro:
            console.print(str(erro), style="bold red")


def principal():
    usuarios = carregarUsuarios()
    if len(usuarios) == 0:
        print("Nenhum usuário carregado. Verifique o usuarios.txt")
        return

    # banner de abertura
    console.print(Panel("[bold]" + NOME_SISTEMA + "[/bold] | " + NOME_EMPRESA,
                        border_style="cyan", expand=False))

    usuario = None
    while usuario is None:
        login = console.input("[bold]Informe o login do usuário:[/bold] ")
        senha = console.input("[bold]Informe a senha do usuário:[/bold] ")

        usuario = validarLogin(usuarios, login, senha)
        if usuario is None:
            console.print("Acesso negado: login ou senha inválidos. Tente novamente.\n",
                          style="bold red")

    console.print("Bem-vindo(a), [bold]" + str(usuario) + "[/bold]!", style="green")
    executarMenu(usuario, Biblioteca(usuarios))

    # tela de saída
    console.print(Panel("Obrigado por usar o " + NOME_SISTEMA + "! Até logo!",
                        border_style="cyan", expand=False))


if __name__ == "__main__":
    principal()