from model.Livro import Livro
from model.Emprestimo import carregarEmprestimos, listarEmprestimos
from model.Emprestimo import renovarEmprestimo as renovarNaLista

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
        # as funções de empréstimo foram feitas no Emprestimo.py
        self.__emprestimos = carregarEmprestimos(self.__usuarios, self.__livros)

    def addLivro(self, livro):
        self.__livros.append(livro)

    def carregarLivros(self):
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
        print("\n--- Empréstimos ---")
        listarEmprestimos(self.__emprestimos, usuario)

    def visualizarLivros(self):
        print("\n--- Acervo de livros ---")
        for livro in self.__livros:
            print(livro)

    def renovarEmprestimo(self, usuario, codigo):
        renovarNaLista(self.__emprestimos, usuario, codigo)

    def exibirSobre(self):
        print("\n=== Sobre ===")
        print("Empresa:", NOME_EMPRESA)
        print("História:", HISTORIA)
        print("Integrantes:")
        for nome, funcao in INTEGRANTES:
            print(" -", nome, "-", funcao)