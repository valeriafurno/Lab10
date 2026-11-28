import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # TODO
        # Leggo la soglia inserita dall'utente
        valore = self._view.importo_medio_minimo.value

        if valore == "":
            self._view.show_alert("Inserire un importo minimo!")
            return

        try:
            threshold = float(valore.replace(",", "."))
        except ValueError:
            self._view.show_alert("Inserire un valore numerico valido!")
            return

        if threshold < 0:
            self._view.show_alert("L'importo deve essere positivo!")
            return

        # costruisco il grafo filtrando i collegamenti con importo medio >= min_value
        self._model.costruisci_grafo(threshold)

        # pulisco la lista dei risultati precedenti
        self._view.lista_visualizzazione.controls.clear()

        #visualizzo il numero di nodi
        num_nodi = self._model.get_num_nodes()
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di filiali: {num_nodi}")
        )

        # visualizzo il numero di archi
        num_archi = self._model.get_num_edges()
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di collegamenti: {num_archi}")
        )

        # visualizzo tutti i collegamenti
        edges = self._model.get_all_edges()

        for filiale1, filiale2, data in edges:
            peso = data["weight"]

            testo = f"{filiale1.nome} - {filiale2.nome}: {peso:.2f} €"

            self._view.lista_visualizzazione.controls.append(
                ft.Text(testo)
            )

        self._view.update()
