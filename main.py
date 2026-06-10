import psutil
from datetime import datetime
import pandas as pd
import os
from grafico import gerar_grafico

horarios = []
cpu = []
memoria = []
disco = []


def iniciar_monitoramento():

    print("\nMonitoramento iniciado\n")

    horarios.clear()
    cpu.clear()
    memoria.clear()
    disco.clear()

    for i in range(20):

        hora = datetime.now().strftime("%H:%M:%S")

        uso_cpu = psutil.cpu_percent(interval=1)
        uso_memoria = psutil.virtual_memory().percent
        uso_disco = psutil.disk_usage('C:\\').percent

        # ---------- SIMULAÇÃO DE FALHA ----------
        # entre o segundo 8 e 12 força CPU alta
        if 8 <= i <= 12:
            uso_cpu = 85
        # ----------------------------------------

        horarios.append(hora)
        cpu.append(uso_cpu)
        memoria.append(uso_memoria)
        disco.append(uso_disco)

        print(f"{hora} | CPU {uso_cpu}% | MEM {uso_memoria}% | DISCO {uso_disco}%")

    salvar_relatorio()

    print("\nMonitoramento finalizado")
    print("Relatório salvo\n")


def salvar_relatorio():

    os.makedirs("dados", exist_ok=True)

    df = pd.DataFrame({
        "Horario": horarios,
        "CPU (%)": cpu,
        "Memoria (%)": memoria,
        "Disco (%)": disco
    })

    caminho = "dados/relatorio_monitoramento.csv"

    df.to_csv(caminho, index=False)

    print("Relatório salvo em:", caminho)


while True:

    print("\n===== SISTEMA INTELIGENTE DE MONITORAMENTO =====")
    print("1 - Iniciar monitoramento")
    print("2 - Gerar gráfico")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":

        iniciar_monitoramento()

    elif opcao == "2":

        if len(cpu) == 0:
            print("Nenhum dado coletado ainda\n")
        else:
            gerar_grafico(horarios, cpu, memoria, disco)

    elif opcao == "3":

        print("Encerrando sistema...")
        break

    else:
        print("Opção inválida\n")