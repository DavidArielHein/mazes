import pygame
from maze_generator import TEST_MAZE, CELL_SIZE, CELL_COLORS

def main():
    pygame.init()
    screen_size = (1280, 720)
    screen = pygame.display.set_mode(screen_size)
    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill("white")

        draw_maze(screen, TEST_MAZE, CELL_SIZE)

        pygame.display.flip()

        clock.tick(60)

    pygame.quit()


def draw_maze(screen: pygame.Surface, maze_matrix, cell_size):
    init_pos_x = (screen.get_size()[0] - len(maze_matrix[0]) * cell_size) / 2
    init_pos_y = (screen.get_size()[1] - len(maze_matrix) * cell_size) / 2
    
    for row_index, row in enumerate(maze_matrix):
            for col_index, cell in enumerate(row):
                pygame.draw.rect(
                    screen,
                    CELL_COLORS[cell],
                    ((col_index * cell_size) + init_pos_x, (row_index * cell_size) + init_pos_y,
                     cell_size, cell_size)
                )
                    

if __name__ == "__main__":
    main()