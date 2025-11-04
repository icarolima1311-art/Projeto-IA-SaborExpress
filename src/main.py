import pandas as pd
import networkx as nx
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# --- Constantes ---
ARQUIVO_MAPA = 'data/mapa.csv'
ARQUIVO_LOCAIS = 'data/locais.csv'
ARQUIVO_PEDIDOS = 'data/pedidos.csv'
PONTO_INICIAL = 'A' # 'A' é a "Sabor Express"

def carregar_dados():
    """Carrega todos os arquivos CSV."""
    try:
        df_mapa = pd.read_csv(ARQUIVO_MAPA)
        df_locais = pd.read_csv(ARQUIVO_LOCAIS).set_index('local')
        df_pedidos = pd.read_csv(ARQUIVO_PEDIDOS)
        return df_mapa, df_locais, df_pedidos
    except FileNotFoundError as e:
        print(f"Erro: Arquivo não encontrado. Verifique a pasta /data. {e}")
        return None, None, None

def criar_grafo(df_mapa, df_locais):
    """Cria o grafo com NetworkX a partir dos dados do mapa."""
    G = nx.Graph()
    # Adiciona as arestas (ruas) com pesos (distância)
    for _, row in df_mapa.iterrows():
        G.add_edge(row['de'], row['para'], weight=row['peso'])
    
    # Adiciona as coordenadas (pos) aos nós
    posicoes = df_locais.to_dict('index')
    # Transforma {'A': {'coord_x': 1, 'coord_y': 1}} em {'A': (1, 1)}
    pos = {local: (data['coord_x'], data['coord_y']) for local, data in posicoes.items()}
    nx.set_node_attributes(G, pos, 'pos')
    return G

def plotar_grafo(G, titulo="Grafo da Cidade - Sabor Express"):
    """Salva uma imagem do grafo."""
    pos = nx.get_node_attributes(G, 'pos')
    pesos = nx.get_edge_attributes(G, 'weight')
    
    plt.figure(figsize=(10, 7))
    nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=2000, font_size=16)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=pesos, font_color='red')
    plt.title(titulo)
    # Você deve salvar esta imagem e colocá-la no README
    plt.savefig('images/diagrama_grafo.png')
    print("Diagrama do grafo salvo em 'images/diagrama_grafo.png'")

# --- ETAPA 1: CLUSTERING (K-MEANS) ---
def agrupar_pedidos(df_pedidos, k=2):
    """Agrupa pedidos em K clusters usando K-Means."""
    print(f"\n--- ETAPA 1: CLUSTERING (K-Means com K={k}) ---")
    
    # Prepara os dados para o K-Means (apenas coordenadas)
    coordenadas = df_pedidos[['coord_x', 'coord_y']]
    
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    df_pedidos['cluster'] = kmeans.fit_predict(coordenadas)
    
    print("Pedidos agrupados por cluster:")
    clusters = {}
    for i in range(k):
        # NOTA: O ID do cluster pode ser 0 ou 1, a ordem pode mudar
        pedidos_cluster = df_pedidos[df_pedidos['cluster'] == i]['local'].tolist()
        print(f"  Cluster {i+1} (ID Interno {i}): {pedidos_cluster}")
        clusters[f'Cluster {i+1}'] = pedidos_cluster
    
    return clusters

# --- ETAPA 2: ROTEIRIZAÇÃO (A*) ---
def calcular_heuristica(no_atual, no_destino, pos):
    """Calcula a heurística (distância Euclidiana/linha reta) para o A*."""
    (x1, y1) = pos[no_atual]
    (x2, y2) = pos[no_destino]
    return ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5

def encontrar_rota_otimizada(G, pontos_entrega):
    """Encontra a rota ótima passando por todos os pontos (versão simples)."""
    print(f"\n--- ETAPA 2: ROTEIRIZAÇÃO (A*) ---")
    
    pos = nx.get_node_attributes(G, 'pos')
    rota_completa = [PONTO_INICIAL]
    custo_total = 0
    
    # Cria uma cópia da lista para poder modificar
    locais_a_visitar = list(pontos_entrega)
    
    ponto_atual = PONTO_INICIAL
    
    # Enquanto houver locais a visitar
    while locais_a_visitar:
        # Encontra o local mais próximo do ponto atual
        # (Em um caso real, usaríamos o A* para o próximo ponto mais próximo,
        # mas para este projeto (Problema do Caixeiro Viajante),
        # vamos apenas calcular a rota A* do ponto atual para CADA um
        # dos restantes e visitar o mais próximo.)
        
        # Simplificação: Vamos apenas visitar na ordem em que estão na lista.
        # Desafio: Otimizar a ORDEM de visitação (Problema do Caixeiro Viajante)
        # Para este trabalho, vamos apenas calcular o caminho 1 a 1.
        
        proximo_ponto = locais_a_visitar.pop(0)
        
        # Usa A* para encontrar o caminho do ponto atual até o próximo
        rota_segmento = nx.astar_path(G,
                                      source=ponto_atual, 
                                      target=proximo_ponto, 
                                      heuristic=lambda u, v: calcular_heuristica(u, v, pos),
                                      weight='weight')
        
        custo_segmento = nx.astar_path_length(G,
                                              source=ponto_atual, 
                                              target=proximo_ponto,
                                              heuristic=lambda u, v: calcular_heuristica(u, v, pos),
                                              weight='weight')
        
        print(f"  Segmento: {ponto_atual} -> {proximo_ponto}")
        print(f"    Caminho A*: {rota_segmento}")
        print(f"    Custo do Segmento: {custo_segmento} km")
        
        # Atualiza o ponto atual e a rota
        ponto_atual = proximo_ponto
        # Adiciona a rota (sem repetir o nó inicial)
        rota_completa.extend(rota_segmento[1:])
        custo_total += custo_segmento
        
    print(f"\nRota Otimizada Completa: {' -> '.join(rota_completa)}")
    print(f"Distância Total: {custo_total} km")
    return rota_completa, custo_total


def main():
    df_mapa, df_locais, df_pedidos = carregar_dados()
    if df_mapa is None:
        return
        
    # Cria e plota o grafo (só precisa rodar 1 vez para gerar a imagem)
    G = criar_grafo(df_mapa, df_locais)
    plotar_grafo(G) # Descomente para gerar a imagem do grafo

    # ETAPA 1
    clusters = agrupar_pedidos(df_pedidos, k=2)
    
    # ETAPA 2 (Exemplo: otimizando a rota para o Cluster 2)
    # A ordem dos clusters pode mudar, então vamos pegar um específico
    # Vamos assumir que o 'Cluster 1' é ['F', 'D'] e o 'Cluster 2' é ['C', 'E', 'B']
    # O seu output anterior mostrou que o 'Cluster 2' era ['C', 'E', 'B']
    
    # ATENÇÃO: Os IDs dos clusters (0 e 1) podem se inverter a cada execução
    # Vamos pegar o cluster que tem o 'C' nele, só para garantir
    if 'C' in clusters['Cluster 1']:
        pontos_cluster_escolhido = clusters['Cluster 1']
        nome_cluster = "Cluster 1"
    else:
        pontos_cluster_escolhido = clusters['Cluster 2']
        nome_cluster = "Cluster 2"

    print(f"\nCalculando rota para o {nome_cluster} (Pontos: {pontos_cluster_escolhido})...")
    
    # --- ESTA É A LINHA QUE FOI CORRIGIDA ---
    # Agora ele usa os pontos do cluster calculado, e não mais ['D', 'F']
    encontrar_rota_otimizada(G, pontos_cluster_escolhido)
    

if __name__ == "__main__":
    main()