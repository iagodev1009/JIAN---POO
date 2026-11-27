from rich.console import Console
from rich.panel import Panel

from model.Usuario import Usuario

console = Console(highlight=False)


class Bibliotecario(Usuario):

    def exibirMenu(self):
        opcoes = "1 - Visualizar Empréstimos\n"
        opcoes += "2 - Visualizar Livros\n"
        opcoes += "3 - Sobre\n"
        opcoes += "4 - Sair"
        console.print(Panel(opcoes, title="Menu do Bibliotecário", border_style="magenta", expand=False))

    def executarOpcao(self, opcao, biblioteca):
        if opcao == "1":
            biblioteca.visualizarEmprestimos(None)
        else:
            if opcao == "2":
                biblioteca.visualizarLivros()
            else:
                if opcao == "3":
                    biblioteca.exibirSobre()
                else:
                    if opcao == "4":
                        return False
                    else:
                        raise ValueError("Opção de Menu Inválida!")
        return True