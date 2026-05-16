# main.py
import time
import BuscaLargura as bfs
import BuscaProfundidade as dfs
import BuscaAprofundamentoIterativo as dls

def exibir_menu():
    print("\n" + "="*55)
    print("   IFPI - INTELIGÊNCIA ARTIFICIAL: TRABALHO DE BUSCA   ")
    print("="*55)
    print("1. Executar Busca em Largura (BFS)")
    print("2. Executar Busca em Profundidade (DFS)")
    print("3. Executar Busca em Aprofundamento Iterativo (IDS)")
    print("0. Sair")
    print("="*55)

def exibir_arvore_e_solucao(solucao, gerados, visitados, tempo, all_nodes, nome_alg):
    # 1. Dados analíticos pedidos no item 3 do documento do IFPI [cite: 32]
    print("\n" + "-"*50)
    print(f"  ANÁLISE COMPARATIVA - ALGORITMO: {nome_alg}  ")
    print("-" * 50)
    print(f"[*] Número de passos (tamanho da solução): {len(solucao)}")
    print(f"[*] Total de estados GERADOS na árvore: {gerados}")
    print(f"[*] Total de estados VISITADOS (expandidos): {visitados}")
    print(f"[*] Tempo necessário: {tempo:.6f} segundos")
    print("-" * 50)

    # 2. Exibição da sequência de passos [cite: 33]
    print("\n[+] SEQUÊNCIA DE PASSOS ATÉ A SOLUÇÃO:")
    print("-" * 60)
    print(f"{'Passo':<7} | {'Margem Esquerda':<16} | {'Barco':<10} | {'Margem Direita':<15}")
    print("-" * 60)
    for passo, estado in enumerate(solucao):
        m, c, b = estado
        margem_esq = f"M:{m} C:{c}"
        margem_dir = f"M:{3-m} C:{3-c}"
        pos_barco = "Esquerda" if b == 0 else "Direita"
        print(f"Passo {passo:02d} | {margem_esq:<16} | {pos_barco:<10} | {margem_dir:<15}")
    print("-" * 60)

    # 3. Exibição da Árvore de Busca sem redundâncias (Item 4 do documento) [cite: 33]
    print("\n[+] ESTRUTURA DA ÁRVORE DE BUSCA (Caminhos Únicos):")
    
    # Agrupa os nós pelo seu estado PAI
    filhos_por_pai = {}
    for n in all_nodes:
        pai_state = n['PARENT']['STATE'] if n['PARENT'] else None
        if pai_state not in filhos_por_pai:
            filhos_por_pai[pai_state] = []
        if n['STATE'] not in [f['STATE'] for f in filhos_por_pai[pai_state]]:
            filhos_por_pai[pai_state].append(n)

    # Função recursiva interna com controle de estados visitados no ramo atual
    def imprimir_ramo(estado_atual, nivel, visitados_no_ramo):
        if estado_atual in visitados_no_ramo or nivel > 4:
            return
        
        # Cria uma cópia do histórico do ramo para não afetar os outros ramos irmãos
        novo_historico = visitados_no_ramo.copy()
        novo_historico.add(estado_atual)

        m, c, b = estado_atual
        pos_barco = "Esq" if b == 0 else "Dir"
        marcador = " <-- [CAMINHO DA SOLUÇÃO]" if estado_atual in solucao else ""
        
        # Imprime o nó atual respeitando o recuo fixo
        print(f"{'    ' * nivel}|-- Estado: (M:{m}, C:{c}, Barco:{pos_barco}){marcador}")
        
        # Se o nó tiver filhos cadastrados, visita-os aumentando o nível
        if estado_atual in filhos_por_pai:
            for filho_node in filhos_por_pai[estado_atual]:
                if filho_node['STATE'] != estado_atual:
                    imprimir_ramo(filho_node['STATE'], nivel + 1, novo_historico)

    if all_nodes:
        # Inicia a impressão a partir da raiz (3, 3, 0) com nível 0 e histórico vazio
        imprimir_ramo(all_nodes[0]['STATE'], 0, set())
def main():
    while True:
        exibir_menu()
        opcao = input("Escolha o algoritmo para rodar: ")

        if opcao == "1":
            problema = bfs.ProblemaMissionariosCanibais()
            t_inicio = time.time()
            solucao, gerados, visitados, all_nodes = bfs.breadthFirstSearch(problema)
            t_fim = time.time()
            exibir_arvore_e_solucao(solucao, gerados, visitados, t_fim - t_inicio, all_nodes, "BFS")

        elif opcao == "2":
            problema = dfs.ProblemaMissionariosCanibais()
            t_inicio = time.time()
            solucao, gerados, visitados, all_nodes = dfs.depthFirstSearch(problema)
            t_fim = time.time()
            exibir_arvore_e_solucao(solucao, gerados, visitados, t_fim - t_inicio, all_nodes, "DFS")

        elif opcao == "3":
            problema = dls.ProblemaMissionariosCanibais()
            t_inicio = time.time()
            solucao, gerados, visitados, all_nodes = dls.iterativeDeepeningSearch(problema)
            t_fim = time.time()
            exibir_arvore_e_solucao(solucao, gerados, visitados, t_fim - t_inicio, all_nodes, "IDS")

        elif opcao == "0":
            print("\nFinalizando aplicação. Boa sorte no trabalho!")
            break
        else:
            print("\n[!] Opção incorreta.")

if __name__ == "__main__":
    main()