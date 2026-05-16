# BuscaAprofundamentoIterativo.py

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
        return {'STATE': problem.estado_inicial, 'PARENT': None, 'DEPTH': 0}

    def getChildNode(self, sucessor, node):
        return {'STATE': sucessor, 'PARENT': node, 'DEPTH': node['DEPTH'] + 1}

    def getActionSequence(self, node):
        caminho = []
        no_atual = node
        while no_atual is not None:
            caminho.append(no_atual['STATE'])
            no_atual = no_atual['PARENT']
        return caminho[::-1]


class Stack:
    def __init__(self):
        self.list = []
    def push(self, item):
        self.list.append(item)
    def pop(self):
        return self.list.pop()
    def isEmpty(self):
        return len(self.list) == 0


search_tree = SearchTree()
class Util:
    Stack = Stack
util = Util()


def depthLimitedSearch(problem, limit, estatisticas, all_nodes):
    node = search_tree.getStartNode(problem)
    frontier = util.Stack()
    frontier.push(node)
    
    if depthLimitedSearch_is_first_node(all_nodes, node):
        all_nodes.append(node)
        estatisticas['gerados'] += 1

    while not frontier.isEmpty():
        node = frontier.pop()
        estatisticas['visitados'] += 1

        if problem.isGoalState(node['STATE']):
            return search_tree.getActionSequence(node)

        if node['DEPTH'] < limit:
            for sucessor in problem.expand(node['STATE']):
                child_node = search_tree.getChildNode(sucessor, node)
                all_nodes.append(child_node)
                estatisticas['gerados'] += 1
                frontier.push(child_node)
                
    return None

def depthLimitedSearch_is_first_node(all_nodes, node):
    return not any(n['STATE'] == node['STATE'] and n['PARENT'] is None for n in all_nodes)


def iterativeDeepeningSearch(problem):
    estatisticas = {'gerados': 0, 'visitados': 0}
    all_nodes = []
    depth = 0
    while True:
        result = depthLimitedSearch(problem, depth, estatisticas, all_nodes)
        if result is not None:
            return result, estatisticas['gerados'], estatisticas['visitados'], all_nodes
        depth += 1