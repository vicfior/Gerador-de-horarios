import random
import copy
import matplotlib.pyplot as plt

# Lista de dias, horários, professores, turmas, disciplinas e salas
lista_dias = ['segunda-feira', 'terça-feira', 'quarta-feira', 'quinta-feira', 'sexta-feira']
lista_horarios = ['08h15 às 11h', '11h às 12h15', '18h às 19h15', '19h15 às 22h']
lista_professores = ['Davi Ribeiro', 'Danilo Araujo', 'Anna Rodrigues',
                     'Letícia Fernandes', 'Luiz Costa', 'Pedro Pereira']
lista_turmas = ['Turma A e Turma B', 'Turma C e Turma D']
lista_disciplinas = ['Tópicos de Banco de Dados', 'Inteligência Artificial II',
                     'Sistemas Distribuídos',
                     'Análise de Algoritmos', 'Administração de Serviços de Internet',
                     'Interface Humano Computador']
lista_salas = ['JB3', 'JA2/3 ', 'JB5']

# Divisão dos horários em matutino e noturno para melhor separação da grade horária
horarios_manha = ['08h15 às 11h', '11h às 12h15']
horarios_noite = ['18h às 19h15', '19h15 às 22h']
# Divisão dos horários em blocos curtos e longos para representação das matérias híbridas
blocos_curtos = ['11h às 12h15', '18h às 19h15']
blocos_longos = ['08h15 às 11h', '19h15 às 22h']

# Dicionário de especialidades dos professores
especialidades = {
    'Inteligência Artificial II': 'Letícia Fernandes',
    'Interface Humano Computador': 'Anna Rodrigues',
    'Tópicos de Banco de Dados': 'Davi Ribeiro',
    'Sistemas Distribuídos': 'Danilo Araujo',
    'Análise de Algoritmos': 'Luiz Costa',
    'Administração de Serviços de Internet': 'Pedro Pereira'
}

# Currículo base das matérias para separação semanal das aulas, 
# estabelecendo um limite semanal de carga horária
curriculo_base = [
    # --- 5 Aulas da Turma A e B (Matutino) ---
    {'turma': 'Turma A e Turma B', 'disciplina': 'Inteligência Artificial II'},
    {'turma': 'Turma A e Turma B', 'disciplina': 'Tópicos de Banco de Dados'},
    {'turma': 'Turma A e Turma B', 'disciplina': 'Sistemas Distribuídos'},
    {'turma': 'Turma A e Turma B', 'disciplina': 'Análise de Algoritmos'},
    {'turma': 'Turma A e Turma B', 'disciplina': 'Interface Humano Computador'},
    {'turma': 'Turma A e Turma B', 'disciplina': 'Administração de Serviços de Internet'},

    # ---  Aulas da Turma C e D (Noturno) ---
    {'turma': 'Turma C e Turma D', 'disciplina': 'Inteligência Artificial II'},
    {'turma': 'Turma C e Turma D', 'disciplina': 'Tópicos de Banco de Dados'},
    {'turma': 'Turma C e Turma D', 'disciplina': 'Sistemas Distribuídos'},
    {'turma': 'Turma C e Turma D', 'disciplina': 'Análise de Algoritmos'},
    {'turma': 'Turma C e Turma D', 'disciplina': 'Interface Humano Computador'},
    {'turma': 'Turma C e Turma D', 'disciplina': 'Administração de Serviços de Internet'}
]

def newpop(tamanho_populacao):
    """
    Cria uma população inicial aleatória.

    Parameters
    ----------
    tamanho_populacao : int
        O tamanho da população.

    Returns
    -------
    list
        A população inicial.
    """
    # laço para criar o cromossomo da população
    populacao = []
    for _ in range(tamanho_populacao):
        cromossomo = []
        # laço para criar a grade de aulas, baseado no currículo base
        for aula_obrigatoria in curriculo_base:
            aula = {
                'dia': random.choice(lista_dias),
                'horario': '', 
                'disciplina': aula_obrigatoria['disciplina'], 
                'professor': especialidades[aula_obrigatoria['disciplina']], 
                'turma': aula_obrigatoria['turma'], 
                'sala': random.choice(lista_salas)
            }
            # Condição para escolher os blocos de horários
            if aula['disciplina'] in ['Interface Humano Computador'] or aula['disciplina'] in ['Administração de Serviços de Internet']:
                aula['horario'] = random.choice(blocos_curtos)
            else:
                aula['horario'] = random.choice(blocos_longos)
            # adiciona a aula no cromossomo
            cromossomo.append(aula)
        # adiciona o cromossomo na população
        populacao.append(cromossomo)

    return populacao

def contar_conflitos(cromossomo):
    """
    Conta o número de conflitos em um cromossomo.
    
    Os conflitos considerados são:
    - Professor alocado em mais de uma turma  no mesmo horário
    - Uma turma alocada em mais de uma aula no mesmo horário.
    - Aulas que ocorrem na Turma A e B e horário noturno.
    - Aulas que ocorrem na Turma C e D e horário matutino.
    
    Parameters
    ----------
    cromossomo : list
        O cromossomo que se deseja contar os conflitos.
    
    Returns
    -------
    int
        O número de conflitos no cromossomo.
    """
    count = 0
    tamanho = len(cromossomo)
    # laço para penalizar conflitos de turmas matutinas e noturnas
    for i in range(tamanho):
        aula_atual = cromossomo[i]
        if (aula_atual['turma'] in ['Turma A e Turma B'] and aula_atual['horario'] in horarios_noite):
            count += 10
        if (aula_atual['turma'] in ['Turma C e Turma D'] and aula_atual['horario'] in horarios_manha):
            count += 10
        # laço com penalizações leves para contar os conflitos gerais do cromossomo
        for j in range(i+1, tamanho):
            aula_comparada = cromossomo[j]
            # conflito de dias e horários iguais para o mesmo professor
            if (aula_atual['dia'] == aula_comparada['dia'] and
                aula_atual['horario'] == aula_comparada['horario'] and
                aula_atual['professor'] == aula_comparada['professor']):
                count += 1

            # conflito de dias e horários iguais para a mesma sala
            if (aula_atual['dia'] == aula_comparada['dia'] and
                aula_atual['horario'] == aula_comparada['horario'] and
                aula_atual['sala'] == aula_comparada['sala']):
                count += 1

            # conflito de dias e horários iguais para a mesma turma
            if (aula_atual['dia'] == aula_comparada['dia'] and
                aula_atual['horario'] == aula_comparada['horario'] and
                aula_atual['turma'] == aula_comparada['turma']):
                count += 1
    return count

def funcao_fitness(populacao):
    """
    Calcula a fitness da população.

    A fitness é calculada como 1 / (número de conflitos + 1).

    Parameters
    ----------
    populacao : list
        A lista de cromossomos da população.

    Returns
    -------
    list
        A lista com a fitness de cada cromossomo da população.
    """
    notas_populacao = []
    for cromossomo in populacao:
        fitness = 1 / (contar_conflitos(cromossomo) + 1)
        notas_populacao.append(fitness)
    return notas_populacao

def selecao_ranking(populacao, notas):
    """
    Seleciona os pais da população para a próxima geração baseado na fitness.

    A seleção é realizada com base na fitness dos pais. Os pais com melhor fitness têm mais chance de ser selecionados.

    Parameters
    ----------
    populacao : list
        A lista de cromossomos da população.
    notas : list
        A lista com a fitness de cada cromossomo da população.

    Returns
    -------
    list
        A lista com os pais selecionados para a próxima geração.
    """
    populacao_zipada = list(zip(notas, populacao))
    populacao_zipada.sort(key = lambda x: x[0])
    # Odena a população em ordem crescente
    populacao_ordenada = [item[1] for item in populacao_zipada]
    tamanho = len(populacao)

    # Lista de pesos para a seleção com base na fitness
    pesos_rank = list(range(1, tamanho + 1))

    # Seleciona os pais da população
    pais_selecionados = random.choices(populacao_ordenada, weights=pesos_rank, k=tamanho - 1)

    # Adiciona o campeão da população ao final da lista
    campeao = populacao_ordenada[-1]
    pais_selecionados.append(campeao)

    return pais_selecionados

def cruzamento(pais_selecionados, taxa_cruzamento):
    """
    Realiza o cruzamento entre os pais da população.

    Parameters
    ----------
    pais_selecionados : list
        A lista de pais da população.
    taxa_cruzamento : float
        A probabilidade de ocorrência do cruzamento entre dois pais.

    Returns
    -------
    list
        A lista com a nova geração criada a partir do cruzamento.
    """
    nova_geracao = []
    tamanho = len(pais_selecionados)

    # Cruzamento entre os pais
    for i in range (0, tamanho, 2):
        pai1 = pais_selecionados[i]
        # Verifica se o pai seguinte existe
        if i + 1 < tamanho:
            pai2 = pais_selecionados[i + 1]
        else:
            pai2 = pais_selecionados[0]
        # Cruzamento e geração dos filhos
        if random.random() < taxa_cruzamento:
            ponto_corte = random.randint(1, len(pai1) - 1)
            filho1 = pai1[:ponto_corte] + pai2[ponto_corte:]
            filho2 = pai2[:ponto_corte] + pai1[ponto_corte:]

            nova_geracao.append(filho1)
            nova_geracao.append(filho2)
        else:
            nova_geracao.append(pai1)
            nova_geracao.append(pai2)
    return nova_geracao[:tamanho]

def mutacao(populacao, taxa_mutacao):
    # listas originais para fazer pequenas mutações nos cromossomos (como fez o autor)
    """
    Realiza mutações nos cromossomos da população.

    Parameters
    ----------
    populacao : list
        A lista de cromossomos da população.
    taxa_mutacao : float
        A probabilidade de ocorrência da mutação.

    Returns
    -------
    list
        A lista com a população mutada.
    """
    # listas originais para fazer pequenas mutações nos cromossomos
    lista_dias = ['segunda-feira', 'terça-feira', 'quarta-feira', 'quinta-feira', 'sexta-feira']
    lista_salas = ['JB3', 'JA2/3 ', 'JB5']

    # Realiza mutações nos cromossomos
    for individuo in populacao:
        # Verifica se a mutação ocorre
        if random.random() < taxa_mutacao:
            # Escolhe um dia ou uma sala aleatoriamente
            indice_aula = random.randint(0, len(individuo) -1)
            alvo = random.choice(['dia', 'sala'])
            if alvo == 'dia':
                individuo[indice_aula]['dia'] = random.choice(lista_dias)
            elif alvo == 'sala':
                individuo[indice_aula]['sala'] = random.choice(lista_salas)

    return populacao

def imprimir_grade(horario, geracao_encontrada, numero_solucao):
    """Função auxiliar para organizar e imprimir a grade no terminal"""
    ordem_dias = {
        'segunda-feira': 1,
        'terça-feira': 2,
        'quarta-feira': 3,
        'quinta-feira': 4,
        'sexta-feira': 5
    }
    
    horario.sort(key=lambda aula: (ordem_dias[aula['dia']], aula['horario']))
    
    print("\n" + "="*80)
    titulo = f"🏆 SOLUÇÃO PERFEITA #{numero_solucao} (Encontrada na Geração {geracao_encontrada:03d}) 🏆"
    print(titulo.center(80))
    print("="*80)
    
    dia_atual = ""
    for aula in horario:
        if aula['dia'] != dia_atual:
            print("-" * 80) 
            dia_atual = aula['dia']
            
        print(f"[{aula['dia']:>13} | {aula['horario']:>14}] {aula['disciplina']} ({aula['turma']}) -> Prof. {aula['professor']} na Sala {aula['sala']}")
    print("="*80 + "\n")


def main():
    TAMANHO_POP = 50
    GERACOES = 100
    TAXA_CRUZAMENTO = 0.8
    TAXA_MUTACAO = 0.1

    populacao_atual = newpop(TAMANHO_POP)
    
    # Lista para guardar o "Hall da Fama"
    solucoes_perfeitas = []

    # Lista para plotar o gráfico no final
    historico_melhor_fitness = []

    for geracao in range(GERACOES):
        notas = funcao_fitness(populacao_atual)
        maior_nota = max(notas)
        historico_melhor_fitness.append(maior_nota)
        indice_campeao = notas.index(maior_nota)
        melhor_horario = populacao_atual[indice_campeao]

        if maior_nota == 1.0:
            print(f"-> Geração {geracao:03d} | Melhor Nota: {maior_nota:.4f} (Solução Perfeita!)")
            
            # Guarda um DICIONÁRIO na lista, contendo a geração e uma cópia da grade
            solucoes_perfeitas.append({
                'geracao': geracao,
                'grade': copy.deepcopy(melhor_horario) 
            })
        else:
            print(f"-> Geração {geracao:03d} | Melhor Nota: {maior_nota:.4f}")

        pais = selecao_ranking(populacao_atual, notas)
        filhos = cruzamento(pais, TAXA_CRUZAMENTO)
        populacao_atual = mutacao(filhos, TAXA_MUTACAO)

    print("\n\n" + "*"*80)
    print(" RELATÓRIO FINAL DE EVOLUÇÃO ".center(80, "*"))
    print("*"*80)
    
    total = len(solucoes_perfeitas)
    print(f"\nO Algoritmo encontrou {total} soluções perfeitas em {GERACOES} gerações.\n")
    
    if total > 0:
        contador = 1
        for campeao in solucoes_perfeitas:
            imprimir_grade(campeao['grade'], campeao['geracao'], contador)
            contador += 1
    else:
        print("O algoritmo não convergiu para uma nota 1.0 nesta execução.")

    # Geração do gráfico
    print("\nGerando gráfico de evolução da aptidão (fitness)...")
    plt.figure(figsize=(10, 6))
    plt.plot(range(GERACOES), historico_melhor_fitness, marker='o', linestyle='-', color='b', markersize=4)
    plt.title('Evolução da Melhor Aptidão (Fitness) ao Longo das Gerações', fontsize=14)
    plt.xlabel('Gerações', fontsize=12)
    plt.ylabel('Aptidão Máxima (1.0 = Sem Conflitos)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()   
    plt.savefig('grafico_evolucao_fitness.png')
    print("Gráfico salvo com sucesso como 'grafico_evolucao_fitness.png'!")

if __name__ == "__main__":
    main()