import matplotlib.pyplot as plt

class GraphVisualization:
    """
    Klasa odpowiedzialna za wizualizację wygenerowanego grafu planarnego
    wraz z uwzględnieniem przypisanych kolorów wierzchołków.
    """
    def __init__(self, original_points: list[tuple[float, float]], start: tuple[float, float], moves: list[tuple[tuple[float, float], tuple[float, float]]]):
        """
        Inicjalizuje obiekt wizualizacji grafu.
        """
        self.points = original_points
        self.start = start
        self.moves = moves

    def generuj_wykres(self, coloring_result: dict[int, int] = None, k_colors: int = 3):
        """
        Rysuje graf na płaszczyźnie dwuwymiarowej. Jeśli podano słownik kolorowania,
        wierzchołki zostaną narysowane w odpowiadających im kolorach.

        Args:
            coloring_result (dict): Słownik {indeks_wierzchołka: numer_koloru}, 
                                   np. {0: 1, 1: 2, 2: 1, ...}.
            k_colors (int): Liczba kolorów, dla których uruchomiono problem.
        """
        plt.figure(figsize=(8, 8))
        
        color_map = {
            1: '#2ecc71',
            2: '#e74c3c',
            3: '#3498db',
            4: '#f1c40f'
        }
        
        if coloring_result:
            plt.title(f"Rozwiązany graf (krawędzi: {len(self.moves)}, Użyte kolory: {len(set(coloring_result.values()))})", fontsize=14)
        else:
            plt.title(f"Wygenerowany graf (ilość krawędzi: {len(self.moves)}, brak rozwiązania dla {k_colors} kolorów)", fontsize=14)
        
        for i, move in enumerate(self.moves):
            (x1, y1), (x2, y2) = move
            label = 'Edge' if i == 0 else ""
            plt.plot([x1, x2], [y1, y2], color='#bdc3c7', linewidth=1.5, label=label, zorder=1)

        for idx, point in enumerate(self.points):
            if coloring_result and idx in coloring_result:
                node_color = color_map.get(coloring_result[idx], 'gray')
            else:
                node_color = 'darkgray'
            
            plt.scatter(point[0], point[1], color=node_color, s=150, edgecolors='black', zorder=2)
            

        plt.scatter(self.start[0], self.start[1], s=170, facecolors='none', edgecolors="#4d0049", linewidths=3, zorder=3, label='Start Node')

        plt.xlim(-0.05, 1.05)
        plt.ylim(-0.05, 1.05)
        plt.grid(True, linestyle='--', alpha=0.3)
        plt.legend(loc='upper right')
        
        plt.show()