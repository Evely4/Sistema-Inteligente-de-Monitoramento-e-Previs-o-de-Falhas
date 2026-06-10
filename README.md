# Sistema Inteligente de Monitoramento e Previsão de Falhas

Este sistem é um projeto de TCC para o curso de Engenharia de Computação ( UNIVESP) é uma ferramenta de monitoramento de infraestrutura computacional desenvolvida em Python. O sistema realiza a coleta de dados de telemetria em tempo real (CPU, Memória e Disco), processando as informações para identificar comportamentos anômalos e auxiliar na prevenção de falhas em sistemas.

## 📝 Metodologia e Validação
O desenvolvimento desta solução seguiu a metodologia proposta no Trabalho de Conclusão de Curso, focada na aplicação prática de técnicas de monitoramento e detecção de falhas. A validação do sistema foi realizada utilizando um computador portátil como ambiente base de pesquisa, garantindo a reprodutibilidade da metodologia definida no TCC.

## 4.2. Especificações do Hardware de Teste e Parametrização de Limites
Para a validação experimental do artefato de monitoramento desenvolvido em Python, utilizou-se uma infraestrutura de hardware dedicada. O ambiente de testes controlado foi composto por um computador portátil LENOVO com as seguintes especificações técnicas reais:

* **Processador (CPU):** Intel(R) Core(TM) i5-10210U (4 núcleos, 8 threads, clock básico de 1.60 GHz com clock de turbo até 2.11 GHz).
* **Placa-mãe e Gráficos:** Arquitetura integrada Intel(R) UHD Graphics (128 MB).
* **Memória RAM:** 8,00 GB (com 7,84 GB utilizáveis).
* **Armazenamento:** Unidade de 1,14 TB (com 208 GB de espaço ocupado durante os ensaios).
* **Sistema Operacional:** Windows 11 Pro (Versão 25H2, Compilação do SO 26200.8457).
* **Ferramenta de Coleta:** Biblioteca Python `psutil` (versão 5.9.8) integrada ao interpretador nativo Python 3.12.

O algoritmo do módulo principal foi configurado para inspecionar e catalogar o estado do hardware a partir de regras paramétricas. Para conferir rigor estatístico e evitar alarmes falsos, o grupo estabeleceu faixas de criticidade operacionais baseadas nas folhas de dados (*data sheets*) dos fabricantes combinadas com testes empíricos de estresse computacional.

## 🚀 Funcionalidades
- **Coleta de Telemetria:** Monitoramento automatizado de métricas do sistema via biblioteca `psutil`.
- **Detecção de Anomalias:** O sistema inclui uma rotina de simulação para testar o comportamento do software sob carga elevada.
- **Relatórios Automatizados:** Exportação de dados estruturados em formato `.csv`.
- **Análise Visual:** Módulo de visualização de dados que gera gráficos de séries temporais para suporte à decisão técnica.

## 🛠️ Tecnologias Utilizadas
- **Linguagem:** Python
- **Monitoramento:** `psutil`
- **Análise de Dados:** `pandas`
- **Visualização:** `matplotlib`

## ⚙️ Como Executar

### Pré-requisitos
Certifique-se de ter o Python instalado na sua máquina.

### Instalação
1. Clone este repositório ou baixe os arquivos.
2. No seu terminal, dentro da pasta do projeto, instale as bibliotecas:

    ```bash
   pip install psutil pandas matplotlib

    Execute o script principal:                                                                                                        Bash
python main.py
   
