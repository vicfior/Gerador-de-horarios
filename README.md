# 🧬 Otimização de Horários Acadêmicos com Algoritmos Genéticos

Este projeto implementa um **Algoritmo Genético (AG)** para resolver o problema de geração automática de horários acadêmicos (*timetabling*), um problema clássico de otimização combinatória.

A solução foi desenvolvida com base no artigo:

> Hamid, Q. I. (2025) *Optimizing primary school timetables using genetic algorithms: A real-world case study*

---

## 📌 Sobre o Problema

A criação de grades de horários envolve a alocação de:

- Professores 👨‍🏫  
- Disciplinas 📚  
- Turmas 👥  
- Salas 🏫  
- Horários ⏰  

respeitando diversas restrições, como:

- Um professor não pode estar em dois lugares ao mesmo tempo  
- Uma turma não pode ter duas aulas simultâneas  
- Salas não podem ser duplicadas  
- Restrições de turno (manhã/noite)  

Esse problema é considerado **NP-hard**, tornando inviável resolvê-lo por métodos exatos em larga escala.

---

## 🚀 Solução Proposta

Foi implementado um **Algoritmo Genético**, que simula o processo de evolução natural para encontrar soluções cada vez melhores ao longo das gerações.

### 🧠 Principais características:

✔️ Codificação baseada em valores (*value encoding*)
✔️ Função de fitness baseada na penalização de conflitos
✔️ Seleção por ranking
✔️ Cruzamento de um ponto
✔️ Mutação pontual
✔️ Elitismo (preservação do melhor indivíduo)

---

## 🧬 Estrutura do Cromossomo

Cada indivíduo representa uma grade de horários composta por várias aulas:

```python
{
  'dia': 'segunda-feira',
  'horario': '08h15 às 11h',
  'disciplina': 'Inteligência Artificial II',
  'professor': 'Letícia Fernandes',
  'turma': 'Turma A e Turma B',
  'sala': 'JB3'
}
```
## ⚙️ Parâmetros do Algoritmo

Os principais parâmetros utilizados na execução do algoritmo são apresentados a seguir:

| Parâmetro             | Valor |
|----------------------|-------|
| Tamanho da população | 50    |
| Número de gerações   | 200   |
| Taxa de cruzamento   | 0.8   |
| Taxa de mutação      | 0.1   |

## 📊 Função de Fitness

A qualidade de cada solução é avaliada com base no número de conflitos:

```python
fitness = 1 / (conflitos + 1)
```
Quanto menos conflitos, melhor o indivíduo.

## 🔄 Fluxo do Algoritmo
1. Geração da população inicial
2. Avaliação (fitness)
3. Seleção dos melhores indivíduos
4. Cruzamento
5. Mutação
6. Formação da nova geração
7. Repetição até convergência

## 📈 Resultados

O algoritmo foi capaz de:

- Reduzir significativamente conflitos
- Gerar horários consistentes
- Evoluir soluções ao longo das gerações

Mesmo com uma modelagem simplificada, os resultados demonstram a eficácia dos Algoritmos Genéticos para problemas de escalonamento.

## 🧪 Tecnologias Utilizadas
- Python 🐍
- Programação estruturada
- Conceitos de Inteligência Artificial

## 📁 Estrutura do Projeto
``` Python
📦 projeto-ag-horarios
 ┣ 📜 main.py
 ┣ 📜 README.md
 ┗ 📂 docs (opcional)
```
## 💡 Possíveis Melhorias
- Implementar preferências de professores
- Balanceamento de disciplinas ao longo da semana
- Interface gráfica para visualização
- Uso de bibliotecas como DEAP
- Hibridização com outras metaheurísticas

## 📚 Referências
- Hamid, Q. I. (2025). Optimizing primary school timetables using genetic algorithms: A real-world case study
- Pacheco, M. A. C. (1999). Algoritmos genéticos: princípios e aplicações

## 👩‍💻 Autor
Projeto desenvolvido para fins acadêmicos na área de Inteligência Artificial.

## ⭐ Contribuição
Sinta-se à vontade para abrir issues ou contribuir com melhorias!
