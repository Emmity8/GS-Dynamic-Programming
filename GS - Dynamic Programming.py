import random
import pandas as pd
from datetime import datetime, timedelta


# ====================================================================
# GLOBAL SOLUTION - ENGENHARIA DE SOFTWARE
# Disciplina: Dynamic Programming
# Integrantes:
# - Guilherme Moura Gama (RM: 562162)
# - Guilherme Ruiz Costa (RM: 563236)
# - Júlio César Augusto Vieira (RM: 563366)
# ====================================================================

# Criando as classes base

class Operador:
    def __init__(self, id_operador, nome, turno):
        self.id_operador = id_operador
        self.nome = nome
        self.turno = turno


class Satelite:
    def __init__(self, id_satelite, nome):
        self.id_satelite = id_satelite
        self.nome = nome


# ----- Estrutura de Fila -----
class FilaDeAlertas:
    # Usando lista normal do Python pra simular a fila (FIFO - First In, First Out)
    def __init__(self):
        self.itens = []

    # funcao def pra adicionar no final da fila
    def entrar_na_fila(self, alerta):
        self.itens.append(alerta)

    # funcao def pra tirar o primeiro da fila
    def sair_da_fila(self):
        if len(self.itens) == 0:
            print("A fila já tá vazia!")
            return None
        return self.itens.pop(0)

    def ver_tamanho(self):
        return len(self.itens)

    def gerar_tabela_pandas(self):
        if len(self.itens) == 0:
            return "Sem dados pra mostrar."
        return pd.DataFrame(self.itens)


# ----- Lógica pra gerar a massa de dados -----
def simular_sistema():
    # Cadastrando a gente como os operadores do sistema
    equipe = [
        Operador(1, "Guilherme Gama", "Manhã"),
        Operador(2, "Guilherme Costa", "Tarde"),
        Operador(3, "Júlio Vieira", "Noite")
    ]

    satelites = [Satelite(10, "Sat-Amazônia"), Satelite(20, "Sat-Cerrado")]
    regioes = ["Norte", "Centro-Oeste", "Sul", "Sudeste", "Nordeste"]

    minha_fila = FilaDeAlertas()

    print("=> Iniciando o sistema de monitoramento espacial...")
    print("=> Coletando dados dos sensores térmicos...\n")

    tempo_agora = datetime.now()

    # Gerando 35 alertas simulados
    for i in range(1, 36):
        # Sorteando uma temperatura fake entre 25 e 75 graus
        temp_lida = round(random.uniform(25.0, 75.0), 1)

        # Só consideramos "alerta" se passar de 40 graus
        if temp_lida > 40.0:
            nivel_risco = "CRÍTICO" if temp_lida > 60.0 else "Atenção"

            # Criando o alerta no formato de dicionario
            novo_alerta = {
                "id_alerta": f"REQ-{1000 + i}",
                "horario": (tempo_agora + timedelta(minutes=i)).strftime("%H:%M"),
                "satelite": random.choice(satelites).nome,
                "regiao": random.choice(regioes),
                "temperatura": temp_lida,
                "prioridade": nivel_risco,
                "responsavel": random.choice(equipe).nome  # Sorteia alguem do grupo pra cuidar
            }

            # Jogando o alerta pro final da fila
            minha_fila.entrar_na_fila(novo_alerta)

    return minha_fila


# ====================================================================
# EXECUTANDO O CÓDIGO
# ====================================================================

if __name__ == "__main__":

    # 1. Popula a fila
    fila_trabalho = simular_sistema()

    print(f"Total de alertas capturados na fila agora: {fila_trabalho.ver_tamanho()}")

    # 2. Mostra os dados usando Pandas DataFrame
    print("\n--- TABELA DE ALERTAS PENDENTES ---")
    print(fila_trabalho.gerar_tabela_pandas().to_string(index=False))

    print("\n=====================================================================")
    print("Bora processar essa fila no padrão FIFO (Primeiro a entrar, primeiro a sair)")
    print("=====================================================================\n")

    alertas_graves = 0

    # 3. Lógica pra resolver o problema: Enquanto tiver coisa na fila, a gente processa
    while fila_trabalho.ver_tamanho() > 0:
        alerta_da_vez = fila_trabalho.sair_da_fila()

        # Se for critico, avisa urgente. Se nao, só monitora.
        if alerta_da_vez["prioridade"] == "CRÍTICO":
            print(
                f"🔥 [URGENTE] O operador {alerta_da_vez['responsavel']} acionou os bombeiros na região {alerta_da_vez['regiao']}! (Bateu {alerta_da_vez['temperatura']}°C)")
            alertas_graves += 1
        else:
            print(
                f"👀 [Monitoramento] Alerta {alerta_da_vez['id_alerta']} na região {alerta_da_vez['regiao']} analisado e descartado.")

    print("\n=====================================================================")
    print(f"Fim do expediente. Fila zerada! Total de incêndios graves evitados: {alertas_graves}")