from model.Usuario import Usuario

class Bibliotecario(Usuario):

    def exibirMenu(self):
        print("\n--- Menu do Bibliotecário ---")
        print("1 - Visualizar Empréstimos")
        print("2 - Visualizar Livros")
        print("3 - Sobre")
        print("4 - Sair")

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
