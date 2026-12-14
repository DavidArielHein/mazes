from random import randint, choice, randrange

COORDS_BY_ORIENTATION = {
    'N': lambda row, col: (row - 1, col),
    'E': lambda row, col: (row, col + 1),
    'S': lambda row, col: (row + 1, col),
    'W': lambda row, col: (row, col - 1),
}


def create_maze_matrix(cols: int, rows: int) -> list[list[int]]:
    # Generating an empty maze
    maze_matrix = [[0 for _ in range(cols)] for _ in range(rows)]
    
    # Adding the external walls
    generate_maze_walls(maze_matrix)
    
    # Creating the maze
    recursive_backtracking(maze_matrix)
    
    # Adding start and end points
    valid_start = False
    valid_end = False
    
    while not valid_start or not valid_end:
        if not valid_start:
            start = randint(1, cols - 2)
            if maze_matrix[1][start] == 1:
                valid_start = True
                maze_matrix[0][start] = 2

        if not valid_end:
            end = randint(1, cols - 2)
            if maze_matrix[-2][end] == 1:
                valid_end = True
                maze_matrix[rows - 1][end] = 3
    
    return maze_matrix


def generate_maze_walls(maze_matrix: list[list[int]]):
    rows = len(maze_matrix)
    cols = len(maze_matrix[0])
    
    # Adding external walls
    maze_matrix[0] = [4] * cols
    maze_matrix[-1] = [4] * cols
    
    for i in range(1, rows - 1):
        maze_matrix[i][0] = 4
        maze_matrix[i][-1] = 4


def recursive_backtracking(maze_matrix: list[list[int]]):
    visited_cells = []
    
    # Selecting a random start
    start_row = randrange(1, len(maze_matrix) - 1, 2)
    start_col = randrange(1, len(maze_matrix[0]) - 1, 2)
    coords = (start_row, start_col)
    
    # Adding the first cell visited
    visited_cells.append(coords)
    
    while visited_cells:
        # Mark as visited the last cell
        maze_matrix[coords[0]][coords[1]] = 1
        
        # Get the neighboors of that cell
        neighboors = get_neighboors(maze_matrix, visited_cells[-1])
        if not neighboors:
            visited_cells.pop()
            continue
        
        selected_neighb = choice(neighboors)
        coord_neighb = COORDS_BY_ORIENTATION[selected_neighb](visited_cells[-1][0], visited_cells[-1][1])
        coord_next_cell = COORDS_BY_ORIENTATION[selected_neighb](coord_neighb[0], coord_neighb[1])
        
        maze_matrix[coord_neighb[0]][coord_neighb[1]] = 1     
        maze_matrix[coord_next_cell[0]][coord_next_cell[1]] = 1
        
        visited_cells.append(coord_next_cell)


def get_neighboors(maze_matrix: list[list[int]], coords: tuple[int, int]) -> list[str]:
    neighbors = []
    rows = len(maze_matrix)
    cols = len(maze_matrix[0])
    r, c = coords

    if r - 2 >= 1 and maze_matrix[r - 2][c] == 0:
        neighbors.append('N')

    if c + 2 <= cols - 2 and maze_matrix[r][c + 2] == 0:
        neighbors.append('E')

    if r + 2 <= rows - 2 and maze_matrix[r + 2][c] == 0:
        neighbors.append('S')

    if c - 2 >= 1 and maze_matrix[r][c - 2] == 0:
        neighbors.append('W')

    return neighbors