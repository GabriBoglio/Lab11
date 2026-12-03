from collections import deque
import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._stazioni = {}

    def build_graph(self, year: int):
        self.G.clear()
        self._stazioni = DAO.get_all_stazioni()
        tratte = DAO.get_tratte_fino_anno(year)

        for id1, id2 in tratte:
            s1 = self._stazioni.get(id1)
            s2 = self._stazioni.get(id2)
            if s1 is not None and s2 is not None:
                self.G.add_node(s1)
                self.G.add_node(s2)
                self.G.add_edge(s1, s2)

    def get_nodes(self):
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        if node not in self.G:
            return 0
        return len(list(self.G.neighbors(node)))

    def get_num_connected_components(self):
        return nx.number_connected_components(self.G)

    def get_reachable_bfs_tree(self, start):
        tree = nx.bfs_tree(self.G, source=start)
        return [node for node in tree.nodes() if node != start]

    def get_reachable_iterative(self, start):
        visitati = {start}
        da_visitare = deque([start])
        raggiungibili = []

        while da_visitare:
            corrente = da_visitare.popleft()
            for vicino in self.G.neighbors(corrente):
                if vicino not in visitati:
                    visitati.add(vicino)
                    da_visitare.append(vicino)
                    raggiungibili.append(vicino)

        return raggiungibili

    def get_reachable_recursive(self, start):
        visitati = set()

        def _dfs(nodo):
            visitati.add(nodo)
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    _dfs(vicino)

        _dfs(start)
        return [node for node in visitati if node != start]

    def get_reachable(self, start):
        reachable_bfs = self.get_reachable_bfs_tree(start)
        reachable_iter = self.get_reachable_iterative(start)
        return reachable_bfs if reachable_bfs else reachable_iter
