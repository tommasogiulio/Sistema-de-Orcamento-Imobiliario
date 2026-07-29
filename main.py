import customtkinter as ctk
from imovel import Apartamento, Casa, Estudio
from orcamento import Orcamento
from gerador_csv import gerar_arquivo_csv
from tkinter import messagebox  # 1. Importação da janela de aviso adicionada

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

janela = ctk.CTk()
janela.title("Sistema de Orçamento - Imobiliária R.M")
janela.geometry("500x700")

valor_aluguel_atual = 0.00

def atualizar_campos(escolha):
    check_quartos.pack_forget()
    check_garagem.pack_forget()
    check_filhos.pack_forget()
    entrada_vagas.pack_forget()

    if escolha == "Apartamento":
        check_quartos.pack(pady=10)
        check_garagem.pack(pady=10)
        check_filhos.pack(pady=10)

    elif escolha == "Casa":
        check_quartos.pack(pady=10)
        check_garagem.pack(pady=10)

    elif escolha == "Estúdio":
        check_garagem.pack(pady=10)
        entrada_vagas.pack(pady=10)

def realizar_calculo():
    global valor_aluguel_atual  # 2. Atualiza a variável global
    
    tipo = menu_imovel.get()
    tem_2_quartos = check_quartos.get() == 1
    tem_garagem = check_garagem.get() == 1
    tem_filhos = check_filhos.get() == 1

    if tipo =="Apartamento":
        imovel_escolhido = Apartamento(tem_2_quartos, tem_garagem, tem_filhos)

    elif tipo == "Casa":
        imovel_escolhido = Casa(tem_2_quartos, tem_garagem)

    elif tipo == "Estúdio":
        texto_vagas = entrada_vagas.get()
        qtd_vagas = int(texto_vagas) if texto_vagas.isnumeric() else 0
        imovel_escolhido = Estudio(tem_garagem, qtd_vagas)

    meu_orcamento = Orcamento(imovel_escolhido)
    # Guarda o valor correto em valor_aluguel_atual
    texto_final, valor_aluguel_atual = meu_orcamento.gerar_resumo_tela()

    caixa_resultado.configure(state="normal")
    caixa_resultado.delete("0.0", "end")
    caixa_resultado.insert("0.0", texto_final)
    caixa_resultado.configure(state="disabled")

    botao_csv.configure(state="normal")
    label_aviso_csv.configure(text="")

def exportar_csv():
    if valor_aluguel_atual > 0:
        nome_arq = gerar_arquivo_csv(valor_aluguel_atual)
        
        # 3. Janela de aviso pop-up
        messagebox.showinfo("Sucesso!", f"O arquivo '{nome_arq}' foi gerado e salvo com sucesso!")
        
        label_aviso_csv.configure(text=f"Arquivo '{nome_arq}' gerado!", text_color="green")

titulo = ctk.CTkLabel(janela, text="Orçamento de Imóvel", font=("Arial", 20, "bold"))
titulo.pack(pady=20)

texto_menu = ctk.CTkLabel(janela, text="Selecione o tipo de imóvel")
texto_menu.pack()

menu_imovel = ctk.CTkOptionMenu(janela, values=["Apartamento", "Casa", "Estúdio"], command=atualizar_campos)
menu_imovel.pack(pady=10)

check_quartos = ctk.CTkCheckBox(janela, text="Possui 2 quartos?")
check_garagem = ctk.CTkCheckBox(janela, text="Deseja garagem ou estacionamento?")
check_filhos = ctk.CTkCheckBox(janela, text="Possui filhos?")
entrada_vagas = ctk.CTkEntry(janela, placeholder_text="Nº de vagas extras")

atualizar_campos("Apartamento")

botao_calcular = ctk.CTkButton(janela, text="Calcular", font=("Arial", 15, "bold"), command=realizar_calculo)
botao_calcular.pack(pady=15)

caixa_resultado = ctk.CTkTextbox(janela, width=400, height=150, font=("Arial", 14))
caixa_resultado.pack(pady=10)
caixa_resultado.configure(state="disabled")

botao_csv = ctk.CTkButton(
    janela,
    text="Exportar para CSV",
    fg_color="green",
    hover_color="darkgreen",
    command=exportar_csv,
    state="disabled"
)

botao_csv.pack(pady=10)

label_aviso_csv = ctk.CTkLabel(janela, text="")
label_aviso_csv.pack()

janela.mainloop()