import csv

def gerar_arquivo_csv(valor_aluguel):
    nome_arquivo = "orcamento_12_meses.csv"

    valor_contrato = 2000.00
    parcelas_contrato = 5
    valor_parcela = valor_contrato / parcelas_contrato

    with open(nome_arquivo, mode='w', newline='', encoding='utf-8') as arquivo:
        escritor = csv.writer(arquivo, delimiter=';')

        escritor.writerow(["Mês", "Aluguel (R$)", "Parcela Contrato (R$)", "Total Mês (R$)"])

        for mes in range (1, 13):
            cobranca_contrato = valor_parcela if mes <= parcelas_contrato else 0.00
            total_mes = valor_aluguel + cobranca_contrato

            escritor.writerow([
                f"Mês {mes}",
                f"{valor_aluguel:.2f}",
                f"{cobranca_contrato:.2f}",
                f"{total_mes:.2f}",
            ])

    return nome_arquivo