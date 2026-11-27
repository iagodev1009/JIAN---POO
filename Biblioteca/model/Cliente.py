from rich.console import Console
from rich.panel import Panel

from model.Usuario import Usuario

console = Console(highlight=False)


class Cliente(Usuario):
    def exibirMenu(self):
        opcoes = "1 - Visualizar Empréstimos\n"
        opcoes += "2 - Visualizar Livros\n"
        opcoes += "3 - Renovar Empréstimo\n"
        opcoes += "4 - Sobre\n"
        opcoes += "5 - Sair"
        console.print(Panel(opcoes, title="Menu do Cliente", border_style="cyan", expand=False))

    def executarOpcao(self, opcao, biblioteca):
        if opcao == "1":
            biblioteca.visualizarEmprestimos(self)
        else:
            if opcao == "2":
                biblioteca.visualizarLivros()
            else:
                if opcao == "3":
                    codigo = input("Informe o código do Empréstimo: ")
                    biblioteca.renovarEmprestimo(self, codigo)
                else:
                    if opcao == "4":
                        biblioteca.exibirSobre()
                    else:
                        if opcao == "5":
                            return False
                        else:
                            raise ValueError("Opção de Menu Inválida!")

        return True