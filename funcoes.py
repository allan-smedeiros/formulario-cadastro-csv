import csv
import os
import tkinter as tk
from tkinter import ttk
#os é as funções do sistema operacional (operational sistem)

dados_fretes = "dados_fretes.csv"
dados_clientes = "dados_clientes.csv"

campos_fretes = ["Registro_frete","Origem","Destino","Cliente","Produto","Status"]
campos_clientes = ["registro_clientes","nome","sobrenome","cidade","bairro"]


def abrir_formulario_frete():
  popup_frete = tk.Toplevel()
  popup_frete.title("Adicionar Fretes")
  popup_frete.geometry("400x400")
  
  labels_fretes = ["Registro_frete","Origem","Destino","Cliente","Produto","Status"]
  fretes = {}

  for campo_Dados in labels_fretes:
    #para cada campo que o usuário digitar
    tk.Label(popup_frete, text=campo_Dados).pack(pady=5)
    #essa linha cria todos os textos para o usuário
    entrada_fretes = tk.Entry(popup_frete)
    #entry é o input -> caixa de texto
    entrada_fretes.pack()
    fretes[campo_Dados] = entrada_fretes
  
  def salvar():
    dados = {campo:fretes[campo].get() for campo in fretes}
    adicionar_fretes(dados)
    #fechar automático uma janela
    popup_frete.destroy()

  tk.Button(popup_frete, text="SALVAR", pady=5, command=salvar).pack()
  tk.Button(popup_frete, text="LIMPAR", pady=5).pack()

def abrir_formulario_cliente():
  popup_cliente = tk.Toplevel()
  popup_cliente.title("Adicionar Clientes")
  popup_cliente.geometry("400x400")
  
  labels_clientes = ["registro_clientes","nome","sobrenome","cidade","bairro"]
  clientes = {}

  for campo_Dados in labels_clientes:
    #para cada campo que o usuário digitar
    tk.Label(popup_cliente, text=campo_Dados).pack(pady=5)
    #essa linha cria todos os textos para o usuário
    entrada_clientes = tk.Entry(popup_cliente)
    #entry é o input -> caixa de texto
    entrada_clientes.pack()
    clientes[campo_Dados] = entrada_clientes
  
  def salvar():
    dados = {campo:clientes[campo].get() for campo in clientes}
    adicionar_clientes(dados)
    popup_cliente.destroy()

  tk.Button(popup_cliente, text="SALVAR", pady=5, command=salvar).pack()
  tk.Button(popup_cliente, text="LIMPAR", pady=5).pack()


def adicionar_fretes(registro):
  #para manipular o arquivo:
  arquivo = os.path.isfile(dados_fretes)

  with open(dados_fretes, "a", newline="", encoding="utf-8") as arquivo_fretes:
    escrever = csv.DictWriter(arquivo_fretes, fieldnames=campos_fretes)
    #para adicionar os dados no csv:
    escrever.writerow(registro)

def adicionar_clientes(registro):
  #para manipular o arquivo:
  arquivo = os.path.isfile(dados_fretes)

  with open(dados_clientes, "a", newline="", encoding="utf-8") as arquivo_clientes:
    escrever = csv.DictWriter(arquivo_clientes, fieldnames=campos_clientes)
    #para adicionar os dados no csv:
    escrever.writerow(registro)
    

def exibir_fretes():
  #para exibir dados, colocar fator correção: 
  if not os.path.isfile(dados_fretes):
    tk.Message.showerror(f"ERRO ARQUIVO NÃO ENCONTRADO")
    return 
  
  #criar janela da tabela de fretes:
  tabela_fretes = tk.Toplevel()
  tabela_fretes.title("Fretes")
  tabela_fretes.geometry("750x500")

  #quero dizer para tabela os campos que ela tem, ou seja, as colunas:
  colunas_fretes = campos_fretes

  #juntar tabelas com colunas (visualização de árvore):
  tabela = ttk.Treeview(tabela_fretes, columns=colunas_fretes, show="headings")   #comando treeview para mostrar os dados, nele tenho que colocar (onde, colunas, cabeçalho)
  tabela.pack(fill="both")

  #configuração das colunas:
  for colunas in colunas_fretes:
    #chamo o campo de cabeçalho para escrever o cabeçalho das colunas
    tabela.heading(colunas, text=colunas)
    #chamo o campo dolumn para configurar o tamanho de cada uma
    tabela.column(colunas, width=100)

  #ler os dados do csv:
  with open(dados_fretes, "r", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo) #leu o csv

    #mostrar o csv:
    for linha in leitor:
      #para cada linha do csv que leu
      #vou criar um campo o valor
      valor = [linha.get(colunas, "") for colunas in colunas_fretes]
      #o comando insert é para colcoar os valores nas linhas e nas colunas 
      tabela.insert("","end",values=valor)


def exibir_clientes():
  #para exibir dados, colocar fator correção: 
  if not os.path.isfile(dados_clientes):
    tk.Message.showerror(f"ERRO ARQUIVO NÃO ENCONTRADO")
    return 
  
  #criar janela da tabela de fretes:
  tabela_clientes = tk.Toplevel()
  tabela_clientes.title("Fretes")
  tabela_clientes.geometry("750x500")

  #quero dizer para tabela os campos que ela tem, ou seja, as colunas:
  colunas_clientes = campos_clientes

  #juntar tabelas com colunas (visualização de árvore):
  tabela = ttk.Treeview(tabela_clientes, columns=colunas_clientes, show="headings")   #comando treeview para mostrar os dados, nele tenho que colocar (onde, colunas, cabeçalho)
  tabela.pack(fill="both")

  #configuração das colunas:
  for colunas in colunas_clientes:
    #chamo o campo de cabeçalho para escrever o cabeçalho das colunas
    tabela.heading(colunas, text=colunas)
    #chamo o campo dolumn para configurar o tamanho de cada uma
    tabela.column(colunas, width=100)

  #ler os dados do csv:
  with open(dados_clientes, "r", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo) #leu o csv

    #mostrar o csv:
    for linha in leitor:
      #para cada linha do csv que leu
      #vou criar um campo o valor
      valor = [linha.get(colunas, "") for colunas in colunas_clientes]
      #o comando insert é para colcoar os valores nas linhas e nas colunas 
      tabela.insert("","end",values=valor)
