import unittest

from Biblioteca import Biblioteca
from Livro import Livro
from Usuario import Usuario
from CadastroError import CadrastroError
from LivroIndisponivelError import LivroIndisponivelError
from LivroNaoEncontradoError import LivroNaoEncontradoError
from UsuarioNaoEncontradoError import UsuarioNaoEncontradoError


class TestBiblioteca(unittest.TestCase):

    def setUp(self):
        self.biblioteca = Biblioteca("Biblioteca CEFET")

        self.livro1 = Livro("L001", "Dom Casmurro", "Machado de Assis", 1899)
        self.livro2 = Livro("L002", "1984", "George Orwell", 1949)

        self.usuario1 = Usuario("U001", "Ana Souza", "ana@email.com")
        self.usuario2 = Usuario("U002", "Bruno Lima", "bruno@email.com")

        self.biblioteca.adicionar_livro(self.livro1)
        self.biblioteca.adicionar_livro(self.livro2)

        self.biblioteca.cadastrar_usuario(self.usuario1)
        self.biblioteca.cadastrar_usuario(self.usuario2)

    def test_cadastrar_usuario(self):
        self.assertIn(self.usuario1, self.biblioteca.usuarios)

    def test_adicionar_livro(self):
        self.assertIn(self.livro1, self.biblioteca.livros)

    def test_emprestar_livro_deixa_indisponivel(self):
        self.biblioteca.emprestar_livro("L001", "U001")
        self.assertFalse(self.livro1.livro_disponivel())

    def test_emprestimo_cria_emprestimo(self):
        self.biblioteca.emprestar_livro("L001", "U001")
        self.assertEqual(len(self.biblioteca.emprestimos), 1)

    def test_usuario_duplicado_lanca_excecao(self):
        usuario_repetido = Usuario("U001", "Outro Nome", "outro@email.com")

        with self.assertRaises(CadrastroError):
            self.biblioteca.cadastrar_usuario(usuario_repetido)

    def test_livro_indisponivel_lanca_excecao(self):
        self.biblioteca.emprestar_livro("L001", "U001")

        with self.assertRaises(LivroIndisponivelError):
            self.biblioteca.emprestar_livro("L001", "U002")

    def test_livro_nao_encontrado_lanca_excecao(self):
        with self.assertRaises(LivroNaoEncontradoError):
            self.biblioteca.emprestar_livro("L999", "U001")

    def test_usuario_nao_encontrado_lanca_excecao(self):
        with self.assertRaises(UsuarioNaoEncontradoError):
            self.biblioteca.emprestar_livro("L001", "U999")


if __name__ == "__main__":
    unittest.main()