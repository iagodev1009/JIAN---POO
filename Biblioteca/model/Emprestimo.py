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

    def renovar(self):
        if self.getDiasAtraso() > 0:
            raise ValueError("Empréstimo atrasado não pode ser renovado")
        if self.__renovacoes >= MAX_RENOVACOES:
            raise ValueError("Limite de 2 renovações atingido")
        self.__renovacoes += 1

    def __str__(self):
        texto = f"Empréstimo {self.__codigo}\n"
        texto += f"  Cliente: {self.__cliente.getNome()}\n"
        for livro in self.__livros:
            texto += f"  Livro: {livro.getTitulo()}\n"
        texto += f"  Data: {self.__data.strftime(FORMATO_DATA)}\n"
        texto += f"  Devolução: {self.getPrazo().strftime(FORMATO_DATA)}\n"
        if self.getMulta() > 0:
            texto += f"  Multa: R$ {self.getMulta():.2f}\n"
        return texto

def buscarPorCodigo(lista, codigo):
    for item in lista:
        if str(item.getCodigo()) == str(codigo):
            return item
    return None


def carregarEmprestimos(clientes, livros):
    emprestimos = []
    try:
        with open("emprestimos.txt", "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if linha == "":
                    continue
                try:
                    partes = linha.split(";")
                    codigo = partes[0]
                    cliente = buscarPorCodigo(clientes, partes[1])
                    livro = buscarPorCodigo(livros, partes[2])
                    data = datetime.strptime(partes[3], FORMATO_DATA)
                    renovacoes = 0
                    if len(partes) > 4:
                        renovacoes = int(partes[4])
                    if cliente is None or livro is None:
                        raise ValueError("cliente ou livro não encontrado")

                    emprestimo = buscarPorCodigo(emprestimos, codigo)
                    if emprestimo is None:
                        emprestimo = Emprestimo(codigo, cliente, data, renovacoes)
                        emprestimos.append(emprestimo)
                    emprestimo.addLivro(livro)
                except (ValueError, IndexError):
                    print("Linha ignorada:", linha)
    except FileNotFoundError:
        print("Arquivo emprestimos.txt não encontrado.")
    finally:
        print(len(emprestimos), "empréstimo(s) carregado(s).")
    return emprestimos

def salvarEmprestimos(emprestimos):
    with open("emprestimos.txt", "w", encoding="utf-8") as arquivo:
        for emprestimo in emprestimos:
            for livro in emprestimo.getLivros():
                codigo = emprestimo.getCodigo()
                codCliente = emprestimo.getCliente().getCodigo()
                codLivro = livro.getCodigo()
                data = emprestimo.getData().strftime(FORMATO_DATA)
                renovacoes = emprestimo.getRenovacoes()
                arquivo.write(f"{codigo};{codCliente};{codLivro};{data};{renovacoes}\n")

def listarEmprestimos(emprestimos, usuario):
    achou = False
    for emprestimo in emprestimos:
        
        if usuario is None or str(emprestimo.getCliente().getCodigo()) == str(usuario.getCodigo()):
            print(emprestimo)
            achou = True
    if not achou:
        print("Nenhum empréstimo encontrado.")


def renovarEmprestimo(emprestimos, usuario, codigo):
    emprestimo = buscarPorCodigo(emprestimos, codigo)
    if emprestimo is None or str(emprestimo.getCliente().getCodigo()) != str(usuario.getCodigo()):
        print("Empréstimo não encontrado.")
        return
    try:
        emprestimo.renovar()
        salvarEmprestimos(emprestimos)
        print("Renovado! Nova devolução:", emprestimo.getPrazo().strftime(FORMATO_DATA))
    except ValueError as erro:
        print("Não foi possível renovar:", erro)
