from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from model.Livro import Livro
from model.Emprestimo import carregarEmprestimos, salvarEmprestimos, buscarPorCodigo
from model.Emprestimo import FORMATO_DATA, MAX_RENOVACOES

# O rich desenha tabelas, molduras e cores no console
console = Console(highlight=False)

NOME_SISTEMA = "Easy Reading"
NOME_EMPRESA = "JIAN"
HISTORIA = "A JIAN foi fundada em 2026 por estudantes de Engenharia de Software da UniAcademia: João Vitor, Iago, Antônio e Nathan. Nosso lema: tornar a leitura fácil, e a gestão da biblioteca também."
INTEGRANTES = [
    ("Iago", "Desenvolvedor"),
    ("Antônio", "Analista"),
    ("João Vitor", "Desenvolvedor"),
    ("Natan", "Tester / Designer")
]


class Biblioteca:

    def __init__(self, usuarios):
        self.__usuarios = usuarios
        self.__livros = []
        self.carregarLivros()
        # carregar e salvar empréstimos foram feitos no Emprestimo.py
        self.__emprestimos = carregarEmprestimos(self.__usuarios, self.__livros)

    def addLivro(self, livro):
        self.__livros.append(livro)

    def carregarLivros(self):
        # livros.txt: codigo;titulo;autor
        try:
            with open("livros.txt", "r", encoding="utf-8") as arquivo:
                for linha in arquivo:
                    if linha.strip() == "":
                        continue
                    campos = linha.strip().split(";")
                    if len(campos) != 3:
                        print("Linha mal formada ignorada:", linha.strip())
                        continue
                    codigo, titulo, autor = campos
                    self.addLivro(Livro(codigo, titulo, autor))
        except FileNotFoundError:
            print("Erro: arquivo livros.txt não encontrado.")

    def visualizarEmprestimos(self, usuario):
        # usuario None = bibliotecário (vê todos); Cliente = só os dele
        if usuario is None:
            titulo = "Todos os empréstimos"
        else:
            titulo = "Empréstimos de " + usuario.getNome()

        tabela = Table(title=titulo, header_style="bold cyan", show_lines=True)
        tabela.add_column("Código")
        tabela.add_column("Cliente")
        tabela.add_column("Livros")
        tabela.add_column("Data")
        tabela.add_column("Devolução")
        tabela.add_column("Situação")

        achou = False
        for emprestimo in self.__emprestimos:
            if usuario is None or emprestimo.getCliente().getCodigo() == usuario.getCodigo():
                # um livro por linha dentro da célula
                livros = ""
                for livro in emprestimo.getLivros():
                    livros += livro.getTitulo() + "\n"

                devolucao = emprestimo.getPrazo().strftime(FORMATO_DATA)
                devolucao += "\n(renovações: " + str(emprestimo.getRenovacoes())
                devolucao += "/" + str(MAX_RENOVACOES) + ")"

                # atrasado: vermelho com a multa; em dia: verde
                dias = emprestimo.getDiasAtraso()
                if dias > 0:
                    multa = f"{emprestimo.getMulta():.2f}".replace(".", ",")
                    situacao = "[bold red]Atrasado há " + str(dias) + " dia(s)\nMulta: R$ " + multa + "[/bold red]"
                else:
                    situacao = "[green]Em dia[/green]"

                tabela.add_row(str(emprestimo.getCodigo()),
                               emprestimo.getCliente().getNome(),
                               livros.strip(),
                               emprestimo.getData().strftime(FORMATO_DATA),
                               devolucao,
                               situacao)
                achou = True

        if achou:
            console.print(tabela)
        else:
            console.print("Nenhum empréstimo encontrado.", style="yellow")

    def visualizarLivros(self):
        tabela = Table(title="Acervo de livros", header_style="bold cyan")
        tabela.add_column("Código")
        tabela.add_column("Título")
        tabela.add_column("Autor")
        for livro in self.__livros:
            tabela.add_row(livro.getCodigo(), livro.getTitulo(), livro.getAutor())
        console.print(tabela)

    def renovarEmprestimo(self, usuario, codigo):
        emprestimo = buscarPorCodigo(self.__emprestimos, codigo)
        # o cliente só renova empréstimo que é dele
        if emprestimo is None or emprestimo.getCliente().getCodigo() != usuario.getCodigo():
            console.print("Empréstimo não encontrado.", style="bold red")
            return
        try:
            emprestimo.renovar()
            salvarEmprestimos(self.__emprestimos)  # grava para valer na próxima execução
            console.print("Renovado! Nova devolução: " + emprestimo.getPrazo().strftime(FORMATO_DATA),
                          style="bold green")
        except ValueError as erro:
            console.print("Não foi possível renovar: " + str(erro), style="bold red")

    def exibirSobre(self):
        texto = "[bold]Empresa:[/bold] " + NOME_EMPRESA + "\n"
        texto += "[bold]Sistema:[/bold] " + NOME_SISTEMA + "\n\n"
        texto += HISTORIA
        console.print(Panel(texto, title="Sobre", border_style="cyan"))

        tabela = Table(title="Integrantes", header_style="bold cyan")
        tabela.add_column("Nome")
        tabela.add_column("Função")
        for nome, funcao in INTEGRANTES:
            tabela.add_row(nome, funcao)
        console.print(tabela)