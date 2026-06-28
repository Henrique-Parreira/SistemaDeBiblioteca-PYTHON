from datetime import datetime, timedelta

class Emprestimo:
    def __init__(self, livro, usuario):

        self.livro= livro
        self.usuario= usuario
        self.data_emprestimo= datetime.now()
        self.data_devolucao= None
        self.ativo= True

    def emprestimo_ativo(self):
        if self.ativo== True:
            return True
        else:
            return False

    def registrar_devolucao(self):

        self.data_devolucao= self.data_emprestimo+ timedelta(days= 14)
        self.ativo= False

    def resumo_emprestimo(self):
        print(f"O emprestimo do livro  {self.livro.titulo} para o usuario  {self.usuario.nome} na data {self.data_emprestimo} foi realizado com sucesso.")






