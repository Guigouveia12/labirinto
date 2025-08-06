# -*- coding: utf-8 -*-
import time
from maze import Maze
from collections import deque

# Adicionando nova constante para marcação de visitados
Maze.VISITED = 4

def solve_maze_backtracking(maze):
    stack = deque()
    start = maze.get_init_pos_player()
    stack.append(start)

    while stack:
        pos = stack.pop()
        x, y = pos

        if maze.find_prize(pos):
            maze.mov_player(pos)
            print("Tesouro encontrado!")
            return True

        if not maze.is_free(pos):
            continue

        # Marca como visitado
        maze.M[x, y] = Maze.VISITED
        maze.mov_player(pos)
        time.sleep(0.02)  # Visualização

        # Vizinhos: cima, baixo, esquerda, direita
        neighbors = [
            (x-1, y), (x+1, y),
            (x, y-1), (x, y+1)
        ]

        for nx, ny in neighbors:
            if 0 <= nx < maze.M.shape[0] and 0 <= ny < maze.M.shape[1]:
                if maze.is_free((nx, ny)):
                    stack.append((nx, ny))

    print("Caminho não encontrado.")
    return False


if __name__ == "__main__":
    maze_csv_path = "labirinto1.txt"
    maze = Maze()
    maze.load_from_csv(maze_csv_path)
    maze.run()
    maze.init_player()

    solve_maze_backtracking(maze)
    