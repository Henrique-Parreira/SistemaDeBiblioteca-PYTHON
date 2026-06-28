import LivroIndisponivelError
from Livro import Livro
from Usuario import Usuario
from CadastroError import CadrastroError
from Emprestimo import Emprestimo
from LivroIndisponivelError import LivroIndisponivelError
from UsuarioInativoError import UsuarioInativoError
from LivroNaoEncontradoError import LivroNaoEncontradoError
from UsuarioNaoEncontradoError import UsuarioNaoEncontradoError

class Biblioteca:
    def __init__(self, nome):
        self.nome= nome
        self.livros= []
        self.usuarios= []
        self.emprestimos= []

    def adicionar_livro(self, livro):
        for i in range(len(self.livros)):
            if self.livros[i].codigo == livro.codigo:
                print("Livro ja adicionado")


        self.livros.append(livro)

    def cadastrar_usuario(self, usuario):

        for i in range(len(self.usuarios)):
            if self.usuarios[i].matricula == usuario.matricula:
                raise CadrastroError("Matrícula já cadastrada")

        self.usuarios.append(usuario)
        print("Usuário cadastrado com sucesso")






    def buscar_livros_por_titulo(self, titulo):

        encontrado = False

        for i in range(len(self.livros)):

            if self.livros[i].titulo== titulo:

                print(f"Livro encontrado")

                encontrado= True

                break

        if encontrado== False:

            print(f"Livro nao encontrado")

    def buscar_livros_por_autor(self, autor):

        encontrado = False

        livros_encontrados= []

        for i in range(len(self.livros)):

            if self.livros[i].autor == autor:

                encontrado= True

                livros_encontrados.append(self.livros[i])

        if encontrado== True:

            print(f"Autor encontrado seus livros são: ")

            for i in range(len(livros_encontrados)):

                print(livros_encontrados[i].titulo)


        else:
            print(f"Nenhum livro encontrado dessa autoria")

    def listar_livros(self):

        for i in range(len(self.livros)):

            print(self.livros[i].titulo)

    def listar_livros_disponiveis(self):

        for i in range(len(self.livros)):

            if self.livros[i].disponivel== True:

                print(self.livros[i].titulo)

    def emprestar_livro(self, codigo_livro, matriculaemprestimo):
        usuario_encontrado = None
        livro_encontrado = None

        for usuario in self.usuarios:
            if usuario.matricula == matriculaemprestimo:
                usuario_encontrado = usuario
                break

        if usuario_encontrado is None:
            raise UsuarioNaoEncontradoError("Matrícula não encontrada.")

        if not usuario_encontrado.usuario_ativo():
            raise UsuarioInativoError("Usuário desativado.")

        for livro in self.livros:
            if livro.codigo == codigo_livro:
                livro_encontrado = livro
                break

        if livro_encontrado is None:
            raise LivroNaoEncontradoError("Código do livro não encontrado.")

        if not livro_encontrado.livro_disponivel():
            raise LivroIndisponivelError("Livro indisponível para empréstimo.")

        livro_encontrado.livro_emprestar()
        emprestimo = Emprestimo(livro_encontrado, usuario_encontrado)
        self.emprestimos.append(emprestimo)

    def devolver_livro(self, codigo_livro):

        for i in range(len(self.livros)):

            if self.livros[i].codigo == codigo_livro:

                    if self.livros[i].livro_disponivel() == False:

                        for j in range(len(self.emprestimos)):

                            if self.emprestimos[j].livro == self.livros[i]:

                                if self.emprestimos[j].emprestimo_ativo() == True:

                                    self.emprestimos[j].registrar_devolucao()
                                    self.livros[i].disponivel = True

                                    print(f"Livro devolvido com sucesso")
                                    return

                                else:
                                    print(f"Emprestimo ativo nao encontrado")
                                    return


                    else:
                        print(f"Livro nao emprestado")
                        return

        print(f"Codigo do livro nao encontrado")

    def listar_emprestimos_ativos(self):
        for i in range(len(self.emprestimos)):
            if self.emprestimos[i].emprestimo_ativo() == True:
                print({self.emprestimos[i].resumo_emprestimo()})
            else:
                print(f"Nenhum emprestimo ativo")





