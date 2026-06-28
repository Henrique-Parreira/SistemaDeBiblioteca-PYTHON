import CadastroError
from Livro import Livro
from LivroIndisponivelError import LivroIndisponivelError
from Usuario import Usuario
from Emprestimo import Emprestimo
from Biblioteca import Biblioteca

biblioteca=Biblioteca("BibliotecaCEFET")

livro1=Livro("L001","DomCasmurro","MachadodeAssis",1899)

livro2=Livro("L002","1984","GeorgeOrwell",1949)

livro3=Livro("L003","PythonFluente","LucianoRamalho",2015)

usuario1=Usuario("U001","AnaSouza","ana@email.com")

usuario2=Usuario("U002","BrunoLima","bruno@email.com")

biblioteca.adicionar_livro(livro1)

biblioteca.adicionar_livro(livro2)

biblioteca.adicionar_livro(livro3)

try:

    biblioteca.cadastrar_usuario(usuario1)
    biblioteca.cadastrar_usuario(usuario2)

except CadastroError as erro:

    print(f"Erro: {erro}")

    biblioteca.listar_livros()
    biblioteca.listar_livros_disponiveis()

try:
    biblioteca.emprestar_livro("L001","U001")

    #Deveserrecusado,poisolivrojaesta emprestado
    biblioteca.emprestar_livro("L001","U002")

except LivroIndisponivelError as erro:

    print(f"Erro: {erro}")

    biblioteca.listar_emprestimos_ativos()

    biblioteca.devolver_livro("L001")

    biblioteca.listar_livros_disponiveis()

    biblioteca.listar_emprestimos_ativos()