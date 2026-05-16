# BuscaLargura.py

class ProblemaMissionariosCanibais:
    def __init__(self):
        self.estado_inicial = (3, 3, 0)
        self.estado_objetivo = (0, 0, 1)

    def isGoalState(self, estado):
        return estado == self.estado_objetivo

    def valido(self, m, c):
        if not (0 <= m <= 3 and 0 <= c <= 3):
            return False
        if m > 0 and c > m:
            return False
        if (3 - m) > 0 and (3 - c) > (3 - m):
            return False
        return True

    def expand(self, estado):
        m, c, b = estado
        sucessores = []
        for dm, dc in [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]:
            if b == 0:
                novo = (m - dm, c - dc, 1)
            else:
                novo = (m + dm, c + dc, 0)

            if self.valido(novo[0], novo[1]):
                sucessores.append(novo)
        return sucessores


class SearchTree:
    def getStartNode(self, problem):
        return {'STATE': problem.estado_inicial, 'PARENT': None}

    def getChildNode(self, sucessor, node):
        return {'STATE': sucessor, 'PARENT': node}

    def getActionSequence(self, node):
        caminho = []
        no_atual = node
        while no_atual is not None:
            caminho.append(no_atual['STATE'])
            no_atual = no_atual['PARENT']
        return caminho[::-1]


class Queue:
    def __init__(self):
        self.list = []
    def push(self, item):
        self.list.insert(0, item)
    def pop(self):
        return self.list.pop()
    def isEmpty(self):
        return len(self.list) == 0


search_tree = SearchTree()
class Util:
    Queue = Queue
util = Util()


def breadthFirstSearch(problem):
    node = search_tree.getStartNode(problem)
    frontier = util.Queue()
    frontier.push(node)

    closed = set()
    all_nodes = [node] # Armazena todos os nós gerados para desenhar a árvore depois
    
    estados_gerados = 1
    estados_visitados = 0

    while not frontier.isEmpty():
        node = frontier.pop()
        estados_visitados += 1

        if node['STATE'] in closed:
            continue

        closed.add(node['STATE'])

        if problem.isGoalState(node['STATE']):
            caminho = search_tree.getActionSequence(node)
            return caminho, estados_gerados, estados_visitados, all_nodes

        for sucessor in problem.expand(node['STATE']):
            child_node = search_tree.getChildNode(sucessor, node)
            all_nodes.append(child_node)
            estados_gerados += 1
            frontier.push(child_node)

    return [], estados_gerados, estados_visitados, all_nodes