import matplotlib.pyplot as plt
import os

def gerar_grafico(horarios, cpu, memoria, disco):
    # Configuração do limite
    LIMITE_CPU = 50
    
    # Ajuste de estilo e fontes para máxima legibilidade (padrão TCC)
    plt.rcParams.update({'font.size': 14, 'font.weight': 'bold'})
    plt.style.use("seaborn-v0_8-darkgrid")

    # Criando a figura com tamanho amplo (16x8)
    fig, ax = plt.subplots(figsize=(16, 8))

    # Plotagem das linhas com espessura maior para destacar
    ax.plot(horarios, cpu, marker="o", linewidth=2.5, markersize=8, label="CPU")
    ax.plot(horarios, memoria, marker="o", linewidth=2.5, markersize=8, label="Memória")
    ax.plot(horarios, disco, marker="o", linewidth=2.5, markersize=8, label="Disco")

    # Linha do Limite de CPU
    ax.axhline(LIMITE_CPU, linestyle="--", color="blue", linewidth=2, label="Limite CPU")

    # Rótulos dos eixos (O eixo Y está aqui)
    ax.set_ylabel("Uso (%)", fontsize=16, fontweight='bold')
    ax.set_xlabel("Horário", fontsize=16, fontweight='bold')
    ax.set_ylim(0, 105)

    # Lógica de detecção de falha
    inicio_falha = None
    fim_falha = None

    for i in range(len(cpu)):
        if cpu[i] > LIMITE_CPU and inicio_falha is None:
            inicio_falha = i
        if inicio_falha is not None and cpu[i] <= LIMITE_CPU:
            fim_falha = i
            break

    # Se a falha for detectada, destaca no gráfico
    if inicio_falha is not None and fim_falha is not None:
        ax.axvspan(horarios[inicio_falha], horarios[fim_falha], color="red", alpha=0.2, label="Período de falha")

        # Marcar e anotar Início da falha
        ax.scatter(horarios[inicio_falha], cpu[inicio_falha], s=200, color='red', zorder=5)
        ax.annotate(f"Início da falha\n{horarios[inicio_falha]}",
                    xy=(horarios[inicio_falha], cpu[inicio_falha]),
                    xytext=(horarios[inicio_falha], 90),
                    ha="center", fontsize=12, fontweight='bold',
                    arrowprops=dict(arrowstyle="->", color='black'),
                    bbox=dict(boxstyle="round", fc="white"))

        # Marcar e anotar Fim da falha (Falha resolvida)
        ax.scatter(horarios[fim_falha], cpu[fim_falha], s=200, color='red', zorder=5)
        ax.annotate(f"Falha resolvida\n{horarios[fim_falha]}",
                    xy=(horarios[fim_falha], cpu[fim_falha]),
                    xytext=(horarios[fim_falha], 65),
                    ha="center", fontsize=12, fontweight='bold',
                    arrowprops=dict(arrowstyle="->", color='black'),
                    bbox=dict(boxstyle="round", fc="white"))

    # Título e Legenda com fontes grandes
    ax.set_title("Sistema Inteligente de Monitoramento de Recursos\nDetecção de Falhas por Uso de CPU", 
                 fontsize=18, fontweight='bold', pad=20)
    
    ax.legend(fontsize=14, loc='center right')
    plt.xticks(rotation=45, fontsize=12)
    plt.yticks(fontsize=12)
    plt.tight_layout()

    # Salvando o gráfico automaticamente em alta resolução
    nome_arquivo = "grafico_monitoramento_final.png"
    plt.savefig(nome_arquivo, dpi=300)
    print(f"Gráfico gerado com sucesso: {nome_arquivo}")
    
    plt.show()
 