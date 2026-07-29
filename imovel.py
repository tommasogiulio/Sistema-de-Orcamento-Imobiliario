class Imovel:
    def __init__(self, tipo_imovel_solicitado):

        self.tipo = tipo_imovel_solicitado

        if self.tipo == "Apartamento":
            self.valor_base_imovel = 700.00

        elif self.tipo == "Casa":
            self.valor_base_imovel = 900.00

        else:
            self.valor_base_imovel = 1200.00

class Apartamento(Imovel):
    def __init__(self, possui_dois_quartos, deseja_garagem, possui_filhos):
        super().__init__(tipo_imovel_solicitado='Apartamento')

        self.possui_dois_quartos = possui_dois_quartos
        self.deseja_garagem = deseja_garagem
        self.possui_filhos = possui_filhos

    def calcular_valor_final(self):
        valor = self.valor_base_imovel
        if self.possui_dois_quartos:
            valor += 200.00

        if self.deseja_garagem:
            valor += 300.00

        if not self.possui_filhos:
            valor = valor * 0.95

        return valor

class Estudio(Imovel):
    def __init__(self, deseja_estacionamento, vagas_extras=0):
        super().__init__(tipo_imovel_solicitado='Estudio')

        self.deseja_estacionamento = deseja_estacionamento
        self.vagas_extras = vagas_extras

    def calcular_valor_final(self):
        valor = self.valor_base_imovel

        if self.deseja_estacionamento:
            valor += 250.00

        if self.vagas_extras > 0:
            valor += self.vagas_extras * 60.00

        return valor

class Casa(Imovel):
    def __init__(self, possui_dois_quartos, deseja_garagem):
        super().__init__(tipo_imovel_solicitado='Casa')

        self.possui_dois_quartos = possui_dois_quartos
        self.deseja_garagem = deseja_garagem

    def calcular_valor_final(self):
        valor = self.valor_base_imovel
        if self.possui_dois_quartos:
            valor += 250.00
            
        if self.deseja_garagem:
            valor += 300.00

        return valor

            