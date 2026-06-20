import graph_gen as gg, backtracking_solver as bs, local_min_solver as lms, visualize as vis

if __name__ == "__main__":
    N_NODES = 6
    K_COLORS = 3

    #
    graph = gg.GenerateGraph(N_NODES)
    moves = graph.draw_lines()
    
    points = graph.points.copy()
    start = graph.start
    print(graph.adj_list)

    #
    solver = bs.BacktrackingSolver(graph.adj_list, k=K_COLORS)
    wynik_kolorowania = solver.solve()

    # 
    visualization = vis.GraphVisualization(
        original_points=points,
        start=start,
        moves=moves
    )
    
    if wynik_kolorowania:
        print("ok")
        visualization.generuj_wykres(coloring_result=wynik_kolorowania)
    else:
        print(f"nie ok")
        visualization.generuj_wykres()