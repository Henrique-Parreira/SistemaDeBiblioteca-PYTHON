class Livro:

    def __init__(self,codigo, titulo, autor, ano):
            self.codigo= codigo
            self.titulo= titulo
            self.autor= autor
            self.ano= ano
            self.disponivel= True

    def livro_emprestar(self):

        if self.disponivel== True:

            self.disponivel= False

            print(f"Emprestimo realizado com sucesso")

        else:

            print(f"Livro ja emprestado")

    def livro_disponivel(self):

        if self.disponivel== True:

            return True

        else:

           return False

    def desc_livro(self):
        print(f"O livro {self.titulo} feito em {self.ano} por {self.autor} é um livro excelente para grandes leitores! ")







