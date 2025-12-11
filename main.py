import tkinter as tk
#tk inter é uma biblioteca de interface gráfica para python.
from tkinter import ttk
#o ttk é os widgets do python, coisas que posso interagir.
from funcoes import *

#vamor criar a nossa tela | root é o usuário principal do sistema
root = tk.Tk() #criar a tela principal do sistema

root.title("Projeto scrum - Logística")

#criar o tamanho da tela:
root.geometry("400x300") #sempre larguraXaltura -> é contado em pixels.

# ---- CABEÇALHO ----
cabecalho = ttk.Label(
  #qual tela ele vai
  root,
  #qual a informação
  text="Logística Alpha",
  #qual a fonte
  font=("Arial",20,"bold")
  )

subtitulo = ttk.Label(root, text="Frete mais rápido é aqui!", font=("Arial",10,"italic"))

#atribuir na tela
cabecalho.pack(pady=5)
subtitulo.pack(pady=7)
# ---- FIM CABEÇALHO ----

#criar a área dos botoes (é tipo uma div do html)
tela_btn = ttk.Frame(root)
#criei um espaço para os botoes e coloquei na tela principal (root)
tela_btn.pack(pady=20)

#---- CRIAR OS BOTÕES
btn_ver_frete = ttk.Button(tela_btn, text="Ver Fretes", width=20, command=exibir_fretes)     #ttk.Button(onde, texto)
btn_add_frete = ttk.Button(tela_btn, text="Adicionar Frete", width=20, command=abrir_formulario_frete)
btn_ver_cliente = ttk.Button(tela_btn, text="Ver Clientes", width=20, command=exibir_clientes)
btn_add_cliente = ttk.Button(tela_btn, text="Adicionar Cliente", width=20, command=abrir_formulario_cliente)

#---- EXIBIR BOTÕES
#para ver os btn eu crio uma tabela e falo qual linha e qual coluna vai exibir
btn_ver_frete.grid(row=0, column=0, pady=10, padx=10)
btn_add_frete.grid(row=1, column=0, pady=10, padx=10)
btn_ver_cliente.grid(row=0, column=1, pady=10, padx=10)
btn_add_cliente.grid(row=1, column=1, pady=10, padx=10)

#para ver a tela:
root.mainloop()