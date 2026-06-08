import json
import os
import tkinter as tk
from conta import Conta



def cadastrar():
    agencia = input_agencia.get().strip()
    titular = input_titular.get().strip()
    cpf = input_cpf.get().strip()
    if not agencia or not titular or not cpf:
        label_resposta.config(
            text="Erro: Todos os campos são obrigatórios!", fg="red"
        )
        return

    nova_conta = Conta(titular, agencia, cpf)
    dados_nova_conta = nova_conta.to_dict()

    arquivo_nome = "clientes.json"
    contas_existentes = []

    if os.path.exists(arquivo_nome):
        try:
            with open(arquivo_nome, "r", encoding="utf-8") as arquivo:
                contas_existentes = json.load(arquivo)
        except json.JSONDecodeError:
            contas_existentes = []

    contas_existentes.append(dados_nova_conta)

    with open(arquivo_nome, "w", encoding="utf-8") as arquivo:
        json.dump(contas_existentes, arquivo, indent=4, ensure_ascii=False)

    label_resposta.config(
        text=f"Conta de {titular} cadastrada com sucesso!", fg="green"
    )

    input_agencia.delete(0, tk.END)
    input_titular.delete(0, tk.END)
    input_cpf.delete(0, tk.END)


app = tk.Tk()
app.title("BANCO DSB - GERENTE")
app.geometry("400x400")

label_agencia = tk.Label(app, text="AGÊNCIA:")
label_agencia.pack(pady=5)
input_agencia = tk.Entry(app)
input_agencia.pack()

label_titular = tk.Label(app, text="TITULAR:")
label_titular.pack(pady=5)
input_titular = tk.Entry(app)
input_titular.pack()

label_cpf = tk.Label(app, text="CPF:")
label_cpf.pack(pady=5)
input_cpf = tk.Entry(app)
input_cpf.pack()

botao = tk.Button(app, text="Cadastrar", command=cadastrar)
botao.pack(pady=15)

label_resposta = tk.Label(app, text="", font=("Arial", 10, "bold"))
label_resposta.pack(pady=5)

app.mainloop()