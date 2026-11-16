from datetime import datetime, timedelta

#REGRAS GERAIS DO TRABALHO

PRAZO_DEVOLUCAO_DIAS = 14
VALOR_MULTA_DIA = 1.5
MAX_RENOVACOES = 2
MAX_LIVROS = 3
FORMATO_DATA = "%d/%m/%Y"


class Emprestimo:
    def __init__(self , codigo, cliente, data, renovacoes=0):
        self.__codigo = codigo
        self.__cliente = cliente
        self.__data = data
        self.__renovacoes= renovacoes
        self.__livros= []


    def getCodigo(self):
        return self.__codigo

    def getCliente(self):
        return self.__cliente

    def getData(self):
        return self.__data

    def getRenovacoes(self):
        return self.__renovacoes

    def getLivros(self):
        return self.__livros

    def addLivro(self, livro):
        if len(self.__livros) >= MAX_LIVROS:
            raise ValueError("Um empréstimo aceita no máximo 3 livros")
        self.__livros.append(livro)

    def removeLivro(self, livro):
        self.__livros.remove(livro)

    def getPrazo(self):
        return self.__data + timedelta(days=PRAZO_DEVOLUCAO_DIAS * (1 + self.__renovacoes))

    def getDiasAtraso(self):
        atraso = (datetime.now().date() - self.getPrazo().date()).days
        return max(0, atraso)

    def getMulta(self):
        return self.getDiasAtraso() * VALOR_MULTA_DIA * len(self.__livros)
