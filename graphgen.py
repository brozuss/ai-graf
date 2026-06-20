import collections as col
import random as rd
import matplotlib.pyplot as plt 

class GenerateGraph:
    """Klasa generatora losowego grafów planarnych w kwadracie jednostkowym"""
    def __init__(self, n: int):
        """Inicjalizacja grafu.

        Args:
            n (int): liczba wierzchołków do wygenerowania
        """

        self.n = n
        self.points = self._generate_points()
        self.start = rd.choice(self.points)
    
    def _generate_points(self) -> list[tuple[float, float]]:
        """Generuje unikalne punkty.
        Returns:
            list[tuple[float, float]]: Lista współrzędnuch wierzchołków.
        """

        unique_points = set()
        while len(unique_points) < self.n:
            unique_points.add((rd.random(),rd.random()))
        
        return list(unique_points)
    
    def calc_distance(self, point1: tuple[float, float], point2: tuple[float, float]):
        """Oblicza odległość euklidesową.

        Args:
            point1 (tuple): współrzędna pierwszego punktu.
            point2 (tuple): współrzędna drugiego punktu.
        Returns:
            float: odległość tych punktów
        """
        return pow(pow(point1[0]-point2[0], 2) + pow(point1[1]-point2[1], 2),0.5)
    
    def closest_neighbour(self, starter: tuple[float, float], possible_points: list[tuple[float, float]] ) -> int:
        """Szuka index punktu znajdujący się najbliżej punktu startowego.

        Args: 
            starter (tuple[float, float]): Punkt, dla którego szukamy sąsiada.
            possible_points (list[tuple[float, float]]): Lista dostępnych punktów w grafie.

        Returns: 
            int: Indeks najbliższego punktu w liście 'possible_point'.
        """
        min_id = 0
        min_dist = self.calc_distance(starter, possible_points[min_id])
        for i in range(1, len(possible_points)):
            dist = self.calc_distance(starter, possible_points[i])
            if dist < min_dist: 
                min_dist = dist
                min_id = i 
        return min_id
    
    def draw_lines(self) -> list[tuple[tuple[float, float], tuple[float, float]]]:
        """
        Generuje krawędzie grafu planarnego, zachowując brak przecięć linii.

        Algorithm:
        - losowanie aktywnego wierzchołka X z `active_nodes`
        - próba połączenia go z najbliższymi kandydatami i test kolizji 
        - dodanie krawędzi w przypadku braku kolizji oraz uzupełnienie atrybutu `self.adj_list`
        - usunięcie wierzchołka z puli `active_nodes` przy wykorzystaniu wszystkich możliwości
        - powtórzenie powyższych kroków do wyczerpania aktywnych wierzchołków.

        Returns:
            list[tuple[tuple[float, float], tuple[float, float]]]: Lista dodanych krawędzi.
            Każda krawędź to para punktów w formacie ((x1, y1), (x2, y2)).
        """
        moves = []
        self.adj_list = {i: set() for i in range(self.n)}
        active_nodes = list(range(self.n))
        
        while active_nodes:
            x_idx = rd.choice(active_nodes)
            x_point = self.points[x_idx]
            
            candidates = [y for y in range(self.n) if y != x_idx and y not in self.adj_list[x_idx]]
            candidates.sort(key=lambda y: self.calc_distance(x_point, self.points[y]))
            
            for y_idx in candidates:
                new_line = (x_point, self.points[y_idx])
                
                if not self._is_colide(new_line, moves):
                    moves.append(new_line)
                    self.adj_list[x_idx].add(y_idx)
                    self.adj_list[y_idx].add(x_idx)
                    break 
            else:
               active_nodes.remove(x_idx)
        print(self.adj_list)
        return moves, self.adj_list
    
    def _is_colide(self, new_line: tuple[tuple[float, float], tuple[float, float]], existent_lines: list) -> bool:
        """Sprawdza, czy nowa krawędź przecina się z którąkolwiek z istniejących w grafie.

        Args:
            new_line (tuple): Nowa krawędź do sprawdzenia w formacie ((x1, y1), (x2, y2)).
            existent_lines (list): Lista już istniejących krawędzi.

        Returns:
            bool: test result:
                - True jeśli wykryto przecięcie, 
                - False jeśli krawędź jest bezpieczna.
        """
        (x1, y1), (x2, y2) = new_line
        for line in existent_lines:
            (x3, y3), (x4, y4) = line
            x_axis = min(x1, x2) <= max(x3, x4) and min(x3, x4) <= max(x1, x2)
            y_axis = min(y1, y2) <= max(y3, y4) and min(y3, y4) <= max(y1, y2)

            if x_axis and y_axis:
                if self.cut_test(new_line, line):
                    return True
        return False

    def orientation(self, a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]) -> int:
        """
        Określa orientację trzech punktów (podstawa sprawdzania przecięć).

        Returns:
            int: 0 jeśli współliniowe, 1 dla ruchu wskazówek zegara, -1 przeciwnie.
        """
        val = (b[0]-a[0])*(c[1]-b[1]) - (b[1]-a[1])*(c[0]-b[0])
        if val == 0: return 0
        return 1 if val > 0 else -1
    
    def cut_test(self, line1: tuple[float, float], line2: tuple[float, float]) -> bool:
        """
        Sprawdza, czy dwa odcinki przecinają się wewnątrz.

        Args:
            line1 (tuple): Pierwszy odcinek ((x1, y1), (x2, y2)).
            line2 (tuple): Drugi odcinek ((x3, y3), (x4, y4)).

        Returns:
            bool: True jeśli się przecinają, w przeciwnym razie False.
        """
        a1, b1 = line1
        a2, b2 = line2

        if a1 == a2 or a1 == b2 or b2 == b1 or b1 == a2:
            return False
        
        o1 = self.orientation(a1, b1, a2)
        o2 = self.orientation(a1, b1, b2)
        o3 = self.orientation(a2, b2, a1)
        o4 = self.orientation(a2, b2, b1)

        if o1 != o2 and o3 != o4: return True

        return False


class GraphVisualization:
    def __init__(self, original_points: list[tuple[float, float]], start: tuple[float, float], moves: list[tuple[tuple[float, float], tuple[float, float]]]):
        """
        Inicjalizuje obiekt wizualizacji grafu.

        Args:
            original_points (list[tuple[float, float]]): Lista wszystkich współrzędnych wierzchołków grafu.
            start (tuple[float, float]): Współrzędne wierzchołka, który został wybrany jako punkt początkowy.
            moves (list[tuple]): Lista krawędzi grafu, gdzie każda krawędź to para punktów ((x1, y1), (x2, y2)).
        """
        self.points = original_points
        self.start = start
        self.moves = moves

    def generuj_wykres(self):
        """
        Rysuje i wyświetla kompletny graf na płaszczyźnie dwuwymiarowej.

        Funkcja nanosi na wykres:
        - wierzchołki 
        - Wierzchołek startowy
        - Krawędzie łączące wierzchołki

        Returns:
            None: okno z wykresem (plt.show()).
        """
        plt.figure(figsize=(8, 8))
        plt.title(f"Generated graph (Edge count: {len(self.moves)})", fontsize=14)
        
        x_point = [p[0] for p in self.points]
        y_point = [p[1] for p in self.points]
        
        plt.scatter(x_point, y_point, color='darkgray', s=50, label='Points', zorder=2)
        
        plt.scatter(self.start[0], self.start[1], color='red', s=120, edgecolors='black', label='Start', zorder=4)

        for i, move in enumerate(self.moves):
            (x1, y1), (x2, y2) = move
            
            label = 'Path' if i == 0 else ""
            plt.plot([x1, x2], [y1, y2], color='royalblue', linewidth=2, label=label, zorder=1)
            plt.scatter(x2, y2, color='royalblue', s=40, zorder=3)

        plt.xlim(-0.05, 1.05)
        plt.ylim(-0.05, 1.05)
        plt.grid(True, linestyle='--', alpha=0.5)
        plt.legend(loc='upper right')
        
        plt.show()
        
if __name__ == "__main__":
    rd.seed(42)
    graph = GenerateGraph(10)
    points = graph.points.copy()
    start = graph.start
    rd.seed(None)
    moves, connections = graph.draw_lines()

    visualization = GraphVisualization(
        original_points=points,
        start=start,
        moves=moves
    )
    visualization.generuj_wykres()
    


    