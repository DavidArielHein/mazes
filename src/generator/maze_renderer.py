import pygame


CELL_SIZE = 20
CELL_COLORS = {
    0: "black",
    1: "white",
    2: "green",
    3: "red",
    4: "black"
}


def draw_maze(screen: pygame.Surface, maze_matrix):
    init_pos_x = (screen.get_size()[0] - len(maze_matrix[0]) * CELL_SIZE) / 2
    init_pos_y = (screen.get_size()[1] - len(maze_matrix) * CELL_SIZE) / 2
    
    for row_index, row in enumerate(maze_matrix):
            for col_index, cell in enumerate(row):
                pygame.draw.rect(
                    screen,
                    CELL_COLORS[cell],
                    ((col_index * CELL_SIZE) + init_pos_x, (row_index * CELL_SIZE) + init_pos_y,
                     CELL_SIZE, CELL_SIZE)
                )