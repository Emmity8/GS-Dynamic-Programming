# 🛰️ Sistema de Detecção de Incêndios via Satélite (Fila FIFO)

**Global Solution - Engenharia de Software | Disciplina: Dynamic Programming**

Este repositório contém a solução desenvolvida em Python para o processamento de dados de telemetria espacial, simulando o monitoramento de incêndios florestais e a triagem de alertas críticos.

### 👨‍💻 Integrantes da Equipe

* Guilherme Moura Gama (RM: 562162)
* Guilherme Ruiz Costa (RM: 563236)
* Júlio César Augusto Vieira (RM: 563366)

---

## 🎯 1. Definição do Problema

O monitoramento ambiental da "Nova Economia Espacial" gera um volume massivo de dados térmicos capturados por satélites em tempo real. O problema central é: **como processar essa enxurrada de dados de forma ordenada, garantindo que nenhum alerta seja perdido, mas priorizando o acionamento de autoridades para os focos de incêndio críticos?** Sem uma estrutura de dados adequada, os operadores terrestres teriam dificuldade em triar o que é apenas um aquecimento natural do solo e o que é um desastre ambiental em andamento.

## 🧠 2. Lógica para Resolução do Problema

A solução foi construída baseada no conceito **FIFO (First In, First Out)** através de uma estrutura de **Fila (Queue)**.

1. Os sensores captam a temperatura e o sistema descarta automaticamente leituras normais.
2. Leituras acima de 40°C entram no final da fila de processamento como "Alertas".
3. O operador do sistema sempre consome o alerta mais antigo da fila.
4. Durante a leitura, o sistema verifica a chave `"prioridade"` no dicionário de dados. Se a temperatura for superior a 60°C, o alerta é classificado como **CRÍTICO** e os bombeiros são acionados imediatamente. Caso contrário, a área segue apenas em monitoramento preventivo.

## 🏗️ 3. Estruturas de Dados Utilizadas (>30 Informações)

Para atender aos requisitos da disciplina, integramos conceitos de Orientação a Objetos, Listas, Dicionários e Pandas:

* **Fila (Queue):** Implementada na classe `FilaDeAlertas`, gerenciando a ordem de chegada dos incidentes usando `.append()` para inserir e `.pop(0)` para remover.
* **Dicionários:** Os alertas são instanciados como dicionários contendo múltiplos atributos (ID, satélite, região, temperatura, prioridade e operador responsável).
* **Massa de Dados Dinâmica:** O sistema gera programaticamente **35 registros de alertas** em tempo de execução, cumprindo a exigência de possuir uma estrutura populada com mais de 30 informações.
* **DataFrames (Pandas):** Utilizado para formatar e exibir a fila pendente de forma tabular antes do processamento, conforme praticado na lista de exercícios da disciplina.

## ⚙️ 4. Funções (defs) Utilizadas na Lógica

O código foi modularizado utilizando funções `def` para garantir a clareza e reutilização da lógica:

**Na classe FilaDeAlertas:**

* `def __init__(self)`: Inicializa a lista vazia que servirá de fila.
* `def entrar_na_fila(self, alerta)`: Lógica para enfileirar novos dados.
* `def sair_da_fila(self)`: Lógica de remoção e retorno do item (FIFO).
* `def ver_tamanho(self)`: Retorna o número de alertas pendentes.
* `def gerar_tabela_pandas(self)`: Converte a fila atual em um DataFrame Pandas.

**No processamento Principal:**

* `def simular_sistema()`: Função responsável por instanciar os objetos (Satélites e Operadores), gerar a massa de dados randomizada e preencher a fila inicial.

---

## 🚀 Como Executar o Projeto

1. Certifique-se de ter o Python instalado em sua máquina.
2. Instale a biblioteca Pandas (necessária para a visualização da tabela):
```bash
pip install pandas

```


3. Clone este repositório:
```bash
git clone https://github.com/Emmity8/GS-Dynamic-Programming.git

```


4. Navegue até a pasta e execute o script principal:
```bash
python main.py

```


5. Acompanhe no terminal a geração dos dados, a exibição do DataFrame e a simulação da triagem de alertas ao vivo.
