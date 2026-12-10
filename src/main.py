import pygame
from generator.maze_generator import create_maze_matrix
from generator.maze_renderer import draw_maze

def main():
    pygame.init()
    screen_size = (1280, 720)
    screen = pygame.display.set_mode(screen_size)
    clock = pygame.time.Clock()
    running = True

    maze_matrix = create_maze_matrix(10, 10)

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill("white")
        
        draw_maze(screen, maze_matrix)

        pygame.display.flip()

        clock.tick(60)

    pygame.quit()
                    

if __name__ == "__main__":
    main()