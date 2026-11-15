from model.Usuario import Usuario

class Cliente(Usuario):
    def exibirMenu(self):
        print("\n --- Menu do Cliente ---")
        print("1 - Visualizar Empréstimos")
        print("2 - Visualizar Livros")
        print("3 - Renover Empréstimos")
        print("4 - Sobre")
        print("5 - Sair")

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
