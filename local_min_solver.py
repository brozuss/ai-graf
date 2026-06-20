import random as rd

def min_conflict_solver(adj_list: dict[int, set[int]], k: int, max_iterations: int = 10000) -> dict[int, int] | None:
    """
    Args:
        adj_list: Lista sąsiedztwa w formie słownika zbiorów.
        k: Liczba dostępnych kolorów.
        max_iters: Maksymalna liczba iteracji przed poddaniem się.
        
    Returns:
        Słownik {id_wierzchołka: kolor} jeśli znaleziono, w przeciwnym razie None.
    """
    n = len(adj_list)
    if n == 0: return {}

    colors = {node: rd.randint(1, k) for node in range(n)}

    def count_conflicts(node: int, color: int):
        return sum(1 for neighbour in adj_list[node] if colors[neighbour] == color)
    
    conflicted_nodes = {node for node in range(n) if count_conflicts(node, colors[node])>0}
    
    for _ in range(max_iterations):
        if not conflicted_nodes:
            return colors
        
        current_node = rd.choice(tuple(conflicted_nodes))

        best_color = []
        min_color_count = float('inf')

        for color in range(1, k+1):
            conflicts = count_conflicts(current_node, color)
            if conflicts < min_color_count:
                min_color_count = conflicts
                best_color = [color]
            elif conflicts == min_color_count:
                best_color.append(color)
        
        new_color = rd.choice(best_color)

        if new_color != colors[current_node]:
            old_color = colors[current_node]
            colors[current_node] = new_color
        
            if min_color_count == 0:
                conflicted_nodes.remove(current_node)
            else:
                conflicted_nodes.add(current_node) #add zapewnia ze jezeli node juz jest w zestawie nie doda tego samego nodea tylko zignoruje instrukcje

            for neighbour in adj_list[current_node]:
                if colors[neighbour] == old_color:
                    if count_conflicts(neighbour, colors[neighbour]) == 0:
                        conflicted_nodes.discard(neighbour)

                elif colors[neighbour] == new_color:
                    conflicted_nodes.add(neighbour)
    # limit iteracji
    return None

k = 4
max_iterations = 100000

result = min_conflict_solver(connections, k, max_iterations)

if result:
    print("Znaleziono rozwiązanie!")
    # Weryfikacja:
    is_valid = all(result[u] != result[v] for u in connections for v in connections[u])
    print(f"Poprawność weryfikacji: {is_valid}")
else:
    print("Nie znaleziono rozwiązania - ugrzęźnięto w minimum lokalnym (lub zadano k=3 i graf nie jest 3-kolorowalny).")

