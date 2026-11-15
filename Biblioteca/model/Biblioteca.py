# ... - Está em discussão no grupo
NOME_SISTEMA = "Nome do Sistema ..."
NOME_EMPRESA = "Nome da Empresa ..."
HISTORIA = "História da empresa ..."
INTEGRANTES = [
    ("Iago", "Desenvolvedor"),
    ("Antônio", "Analista"),
    ("João Vitor", "Desenvolvedor"),
    ("Natan", "Tester / Designer")
]

class Biblioteca:
    def visualizarEmprestimos(self, usuario):
        print("[em desenvolvimento] empréstimos")

    def visualizarLivros(self):
        print("[em desenvolvimento] livros")

    def renovarEmprestimos(self, usuario, codigo):
        print("[em desenvolvimento] renovar", codigo)

    def exibirSobre(self):
        print("\n=== Sobre ===")
        print("Empresa:", NOME_EMPRESA)
        print("História:", HISTORIA)
        print("Integrantes:", INTEGRANTES)
        for nome, funcao in INTEGRANTES:
            print(" -", nome, " -", funcao)