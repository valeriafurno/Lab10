from dataclasses import dataclass

@dataclass
class Collegamento:
    f1: int
    f2: int
    importo_totale: float
    n_bonifici: int

    def get_importo_medio(self) -> float:
        if self.n_bonifici > 0:
            return float(self.importo_totale / self.n_bonifici)
        return 0.0