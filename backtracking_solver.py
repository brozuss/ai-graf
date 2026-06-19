class BacktrackingSolver:
    def __init__(self, adj_list: dict[int, set[int]], k: int):
        """
        Inicjalizuje solver dla podanego grafu i liczby kolorów.

        Args:
            adj_list (dict): Lista sąsiedztwa grafu {indeks: {sąsiedzi}}.
            k (int): Dopuszczalna liczba kolorów do użycia (np. 3 lub 4).
        """
        self.adj_list = adj_list
        self.k = k
        self.n = len(adj_list)
        self.colors = {}

    def _is_safe(self, node: int, color: int) -> bool:
        """
        Weryfikacja, czy jakikolwiek już pokolorowany sąsiad wierzchołka
        nie posiada takiego samego koloru.

        Args:
            node (int): indeks sprawdzanego wierzchołka.
            color (int): testowany kolor.

        Returns:
            bool: True jeśli kolor jest bezpieczny, False w przypadku konfliktu.
        """
        for neighbor in self.adj_list[node]:
            if self.colors.get(neighbor) == color:
                return False
        return True

    def _backtrack(self, node_idx: int) -> bool:
        """
        Główna, rekurencyjna funkcja algorytmu backtracking.

        Args:
            node_idx (int): Indeks aktualnie przetwarzanego wierzchołka.

        Returns:
            bool: True jeśli znaleziono poprawne pokolorowanie dla całego grafu,
                  False jeśli ścieżka nie może zostać rozwinięta dalej.
        """
        if node_idx == self.n:
            return True

        for color in range(1, self.k + 1):
            if self._is_safe(node_idx, color):
                self.colors[node_idx] = color

                if self._backtrack(node_idx + 1):
                    return True

                del self.colors[node_idx]

        return False

    def solve(self) -> dict[int, int] | None:
        """
        Uruchamia proces kolorowania grafu od pierwszego wierzchołka.

        Returns:
            dict | None: Słownik z przypisanymi kolorami {wierzchołek: kolor} 
                         lub None, jeżeli grafu nie da się pokolorować przy użyciu k kolorów.
        """
        self.colors.clear()
        if self._backtrack(0):
            return self.colors
        return None