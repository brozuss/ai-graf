import collections as col
import random as rd
import matplotlib.pyplot as plt 

class GenerateGraph:
    def __init__(self, n: int):
        self.n = n
        self.points = self._generate_points()
        self.start = rd.choice(self.points)
    
    def _generate_points(self) -> list[tuple[float, float]]:
        unique_points = set()
        while len(unique_points) < self.n:
            unique_points.add((rd.random(),rd.random()))
        
        return list(unique_points)
    
    def calc_distance(self, point1: tuple[float, float], point2: tuple[float, float]):
        return pow(pow(point1[0]-point2[0], 2) + pow(point1[1]-point2[1], 2),0.5)
    
    def closest_neighbour(self, starter: tuple[float, float], possible_points: list[tuple[float, float]] ) -> int:
        min_id = 0
        min_dist = self.calc_distance(starter, possible_points[min_id])
        for i in range(1, len(possible_points)):
            dist = self.calc_distance(starter, possible_points[i])
            if dist < min_dist: 
                min_dist = dist
                min_id = i 
        return min_id
    
    def draw_lines(self) -> list[tuple[float, float]]:
        moves = []
        candidates = list(self.points)

        candidates_for_start = [p for p in candidates if p != self.start]
        first_move_id = self.closest_neighbour(self.start, candidates_for_start)
        first = candidates_for_start[first_move_id]
        
        moves.append((self.start, first))
        used_edges = {(self.start, first), (first, self.start)} 
        
        while True:
            starter = moves[-1][1]
            previous = moves[-1][0]
            pool = [p for p in candidates if p != starter and p != previous]
            
            if not pool:
                break

            pool.sort(key=lambda p: self.calc_distance(starter, p))
            found_valid_move = False
            
            for next_possible in pool:
                new_line = (starter, next_possible)
                
                if new_line in used_edges:
                    continue
                
                if self._is_colide(new_line, moves):
                    continue
                
                moves.append(new_line)
                used_edges.add(new_line)
                used_edges.add((next_possible, starter))
                found_valid_move = True
                break 
                
            if not found_valid_move:
                break
                
        return moves
    
    def _is_colide(self, new_line: tuple[tuple[float, float], tuple[float, float]], existent_lines: list) -> bool:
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
        val = (b[0]-a[0])*(c[1]-b[1]) - (b[1]-a[1])*(c[0]-b[0])
        if val == 0: return 0
        return 1 if val > 0 else -1
    
    def cut_test(self, line1: tuple[float, float], line2: tuple[float, float]) -> bool:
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
        self.points = original_points
        self.start = start
        self.moves = moves

    def generuj_wykres(self):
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
    graph = GenerateGraph(30)
    points = graph.points.copy()
    start = graph.start
    moves = graph.draw_lines()

    visualization = GraphVisualization(
        original_points=points,
        start=start,
        moves=moves
    )
    visualization.generuj_wykres()
    


    