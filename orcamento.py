class Orcamento:
    def __init__(self, imovel):

        self.imovel = imovel
        self.valor_contrato = 2000.00
        self.max_parcelas = 5

    def gerar_resumo_tela(self):

        valor_aluguel = self.imovel.calcular_valor_final()
        valor_parcelado = self.valor_contrato / self.max_parcelas

        texto_resumo = (
            f"ORÇAMENTO\n"
            f"----------------------------------\n"
            f"Aluguel mensal: R$ {valor_aluguel:.2f}\n\n"
            f"TAXA DO CONTRATO\n"
            f"Valor total: R$ {self.valor_contrato:.2f}\n"
            f"Condição: Até {self.max_parcelas}x de R$ {valor_parcelado:.2f}\n"
        )

        return texto_resumo, valor_aluguel
