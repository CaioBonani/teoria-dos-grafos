from matplotlib import pyplot as plt
from arvores_abrangencia import find_abr, find_all_abr, print_main_graphs
import networkx as nx

def distancia_arvores(T1, T2):
    """Distância entre duas árvores = diferença simétrica entre conjuntos de arestas"""
    e1 = {tuple(sorted(e)) for e in T1.edges()}
    e2 = {tuple(sorted(e)) for e in T2.edges()}
    return len(e1.symmetric_difference(e2))

def arvore_central(G):
    G_abr = find_abr(G)
    lista = find_all_abr(G, G_abr)

    lista = [G_abr] + lista

    melhor_arvore = None
    melhor_valor = float("inf")

    for T0 in lista:
        max_d = 0
        for Ti in lista:
            d = distancia_arvores(T0, Ti)
            if d > max_d:
                max_d = d

        if max_d < melhor_valor:
            melhor_valor = max_d
            melhor_arvore = T0

    return melhor_arvore

G = nx.Graph()
G.add_edge("A", "B")
G.add_edge("A", "C")
G.add_edge("A", "E")
G.add_edge("B", "C")
G.add_edge("B", "D")
G.add_edge("C", "D")
G.add_edge("C", "E")
G.add_edge("D", "E")

print_main_graphs(G, find_abr(G))
Tcentral = arvore_central(G)
pos = nx.spring_layout(Tcentral)
nx.draw(Tcentral, pos, node_color='green', with_labels=True, font_color='black', node_size=600, font_size=14, edge_color='black', width=2)
plt.show()
