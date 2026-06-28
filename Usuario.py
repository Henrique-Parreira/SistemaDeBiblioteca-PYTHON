class Usuario:
    def __init__(self, matricula, nome, email):
        self.matricula= matricula
        self.nome= nome
        self.email= email
        self.ativo= True

    def usuario_ativo(self):

        if self.ativo== True:
            return True

        else:
            return False

    def ativar_usuario(self):

        self.ativo = True

    def desativar_usuario(self):

        self.ativo= False

    def desc_usuario(self):
        print(f"O usuario {self.nome} de matricula {self.matricula} e email {self.email} , é um grande leitor! ")
