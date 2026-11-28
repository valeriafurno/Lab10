from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO
        self._nodes = DAO.get_all_filiali()
        self._edges = DAO.get_all_collegamenti()

        if self._nodes is None or self._edges is None:
            return

        self.G = nx.Graph()

        # Aggiungo tutti i nodi(le filiali) al grafo
        self.G.add_nodes_from(self._nodes.values())

        # Esamino tutti i collegamenti
        for collegamento in self._edges:
            peso= collegamento.get_importo_medio() #calcolo l'importo medio dei bonifici
            if peso >= threshold: #verifico se supera la soglia

                # recupero le filiali attraverso i rispettivi ID
                filiale1 = self._nodes[collegamento.f1]
                filiale2 = self._nodes[collegamento.f2]

                #aggiungo il collegamento al grafo
                self.G.add_edge(filiale1, filiale2, weight=peso)


    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO
        return self.G.edges(data=True)

