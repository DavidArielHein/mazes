from random import randint

TEST_MAZE = [
    [0, 2, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 0, 0, 1, 1, 0, 1, 1, 0],
    [0, 1, 1, 0, 0, 1, 1, 1, 0, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 0, 1, 0, 0, 1, 1, 0],
    [0, 0, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 0, 1, 0],
    [0, 1, 1, 0, 1, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 3, 0],
]

def create_maze_matrix(cols: int, rows: int) -> list[list[int]]:
    # Generating an empty maze
    maze_matrix = [[1 for _ in range(cols)] for _ in range(rows)]
    
    # Generating random start and end points
    start = randint(1, cols - 2)
    end = randint(1, cols - 2)
    
    # Adding external walls
    maze_matrix[0] = [0] * cols
    maze_matrix[-1] = [0] * cols
    
    for i in range(1, rows - 1):
        maze_matrix[i][0] = 0
        maze_matrix[i][-1] = 0
    
    # Adding start and end points
    maze_matrix[0][start] = 2
    maze_matrix[rows - 1][end] = 2
    
    return maze_matrix