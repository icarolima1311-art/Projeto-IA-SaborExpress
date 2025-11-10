# 🚀 Rota Inteligente: Otimização de Entregas com Algoritmos de IA

Este projeto foi desenvolvido para a disciplina "Artificial Intelligence Fundamentals" da UniFECAF. O objetivo é criar uma solução de IA para otimizar as rotas de entrega da empresa fictícia "Sabor Express".

## 1. Descrição do Problema e Objetivos

A "Sabor Express" é uma empresa de delivery local que enfrenta grandes desafios logísticos. Durante os horários de pico, as entregas sofrem atrasos devido a rotas ineficientes, definidas manualmente com base na experiência dos entregadores. Isso resulta em alto custo de combustível e, o mais importante, na insatisfação dos clientes.

O objetivo deste projeto é desenvolver uma solução computacional que:
* **Agrupe pedidos próximos:** Utilizar clustering para criar zonas de entrega eficientes.
* **Otimize rotas:** Encontrar o menor caminho entre múltiplos pontos de entrega, usando algoritmos de busca em grafos.

## 2. Abordagem Adotada e Algoritmos

A solução foi dividida em duas etapas principais, utilizando uma combinação de aprendizado não supervisionado e algoritmos de busca clássicos.

### Etapa 1: Clustering de Pedidos (K-Means)

Para otimizar o trabalho de múltiplos entregadores em horários de pico, o algoritmo **K-Means** foi utilizado.
* **O que faz:** O K-Means agrupa os pedidos pendentes em 'K' clusters (zonas) geograficamente próximos.
* **Resultado:** Cada entregador fica responsável por um cluster específico, reduzindo o deslocamento total.

### Etapa 2: Roteirização Otimizada (Algoritmo A*)

Para encontrar a rota mais eficiente dentro de cada cluster, o **Algoritmo A* (A-Estrela)** foi implementado.
* **O que faz:** O $A^{*}$ é um algoritmo de busca em grafo que encontra o caminho de menor custo (neste caso, menor distância) entre um ponto inicial e um destino.
* **Por que $A^{*}$?** Diferente do BFS ou DFS, o $A^{*}$ utiliza uma **heurística** (a distância em linha reta) para tomar decisões mais "inteligentes", explorando primeiro os caminhos que *parecem* ser os mais promissores.
* **Modelagem:** A cidade foi modelada como um grafo, onde os bairros são os **nós** e as ruas são as **arestas** com pesos (distância).

## 3. Diagrama do Grafo / Modelo da Solução

Abaixo está uma representação visual do grafo utilizado para simular o mapa da "Sabor Express".

![Diagrama do Grafo](images/diagrama_grafo.png)

## 4. Análise dos Resultados e Eficiência

O sistema foi testado com um conjunto de 5 pedidos em 6 locais.

### Resultados do Clustering (K=2)
O K-Means dividiu os pedidos em dois clusters (com base no output do terminal):
* **Cluster 1:** ['F', 'D']
* **Cluster 2:** ['C', 'E', 'B']

### Resultados da Roteirização (A*)
O algoritmo $A^{*}$ foi usado para definir a rota do Cluster 2:
* **Rota Otimizada (A*):** O $A^{*}$ definiu a rota **A -> C -> E -> B**.
* **Distância Total:** 21 km.

### Limitações e Melhorias Futuras
* **Limitação Atual:** O modelo é estático e não considera tráfego em tempo real. Além disso, ele não otimiza a *ordem* de visita dos pontos (o Problema do Caixeiro Viajante), apenas calcula o caminho para a sequência dada.
* **Melhoria Futura:** Integrar uma API de tráfego (como Google Maps) para atualizar os "pesos" das arestas dinamicamente.

## 5. Instruções de Execução do Projeto

Para executar este projeto localmente, siga os passos abaixo:

1.  Clone o repositório.
2.  Crie um ambiente virtual: `py -m venv venv`
3.  Ative o ambiente: `.\venv\Scripts\activate`
4.  Instale as bibliotecas necessárias:
    ```bash
    pip install pandas scikit-learn networkx matplotlib
    ```
5.  Execute o script principal:
    ```bash
    python src/main.py
    ```

## 6. Vídeo Pitch

https://youtu.be/XPUwXAY89Nw
