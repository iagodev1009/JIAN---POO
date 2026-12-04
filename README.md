# 📚 Easy Reading

**Sistema de Gerenciamento de Biblioteca - Trabalho Final de Orientação a Objetos (UniAcademia)**

[Python](https://www.python.org/) [rich](https://github.com/Textualize/rich)

## 💡 Sobre o Sistema

Easy Reading é um sistema acadêmico em console, desenvolvido pela empresa fictícia **JIAN** para simular funcionalidades básicas de uma biblioteca. O projeto foi criado como trabalho final da disciplina de Orientação a Objetos na UniAcademia (Prof. Marcos Miguel), com o objetivo de aplicar conceitos fundamentais de programação orientada a objetos em Python. O sistema implementa dois perfis de usuário (cliente e bibliotecário), cada um com o seu menu e as suas funcionalidades.

## 🔧 Stack Tecnológica

O projeto foi construído utilizando:

- **Linguagem:** Python 3
- **Biblioteca externa:** rich (tabelas, molduras e cores no console)
- **Dados:** arquivos de texto (`.txt`)

## 👥 Equipe

| Integrante | Função |
| --- | --- |
| Iago | Desenvolvedor (usuários, login e menus) |
| Antônio | Analista |
| João Vitor | Desenvolvedor (empréstimos) |
| Natan | Tester / Designer |

## ⚙️ Funcionalidades e Regras

- Login com `usuarios.txt`, que pede de novo se login ou senha estiverem errados
- Visualizar empréstimos, visualizar livros, renovar empréstimo e tela Sobre
- Prazo de devolução de 14 dias
- Até 2 renovações, de +14 dias cada
- Empréstimo atrasado não pode ser renovado
- Multa de R$ 1,50 por dia, por livro
- De 1 a 3 livros por empréstimo

## 📦 Guia de Instalação e Execução

### Requisitos do Sistema

Antes de iniciar, certifique-se de ter instalado:

- Python 3
- pip
- Terminal de linha de comando compatível

### Processo de Configuração

**Etapa 1: Navegação até o Diretório do Projeto**

Acesse o diretório raiz do projeto pelo terminal. Para confirmar que você está no local correto, execute o comando apropriado:

| Sistema Operacional | Comando |
| --- | --- |
| Linux / macOS | `ls` |
| Windows | `dir` |

A listagem deve exibir os seguintes itens essenciais:

- Arquivo `main.py` (início do programa)
- Diretório `model/` (classes)
- Arquivos `usuarios.txt`, `livros.txt`, `emprestimos.txt` e `requirements.txt`

**Etapa 2: Instalação das Dependências**

Instale a biblioteca `rich` executando:

```bash
pip install -r requirements.txt
```

**Etapa 3: Inicialização da Aplicação**

Para iniciar o sistema, execute:

```bash
python main.py
```

O sistema será iniciado e pedirá o login. Rode sempre de dentro da pasta onde estão o `main.py` e os arquivos `.txt`.

## 🔐 Credenciais de Acesso

O sistema disponibiliza contas pré-configuradas para demonstração e testes de funcionalidades:

### 📋 Perfil Administrativo - Bibliotecário

Visualiza os empréstimos de todos os clientes e o acervo de livros.

- 📧 **Login:** ana
- 🔑 **Senha:** admin
- 👔 **Função:** Bibliotecário

### 🧑‍🤝‍🧑 Perfil Cliente

Consulta os próprios empréstimos, vê o acervo e renova empréstimos.

- 📧 **Login:** maria
- 🔑 **Senha:** 123
- 📖 **Função:** Cliente

Outros clientes de teste: `joao` / `456`, `carla` / `789` e `pedro` / `321`.

## 🗂️ Estrutura do Projeto

```
main.py              login, menu e função principal
model/
  Usuario.py         classe abstrata
  Cliente.py         herda de Usuario
  Bibliotecario.py   herda de Usuario
  Livro.py
  Emprestimo.py      prazo, atraso, multa e renovação
  Biblioteca.py      acervo e telas
usuarios.txt         codigo;nome;tipo;login;senha
livros.txt           codigo;titulo;autor
emprestimos.txt      codigoEmprestimo;codigoCliente;codigoLivro;data;renovacoes
requirements.txt
```

## 🧠 Conceitos de OO Aplicados

- Classe abstrata (`Usuario`) e herança (`Cliente`, `Bibliotecario`)
- Polimorfismo (`exibirMenu` e `executarOpcao`)
- Encapsulamento (atributos privados com getters e setters)
- Associação 1 (Empréstimo → Cliente) e n (Empréstimo → 1 a 3 Livros)
- Tratamento de exceções e leitura/gravação de arquivos

## ✨ Inovação: biblioteca rich

Usamos a biblioteca [rich](https://github.com/Textualize/rich) para deixar o console mais legível: menus em molduras, tabelas de empréstimos e livros, e cores (verde para em dia, vermelho para atrasado). Ela não muda a lógica do sistema, só a apresentação.
