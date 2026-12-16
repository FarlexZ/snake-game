import pygame
import random
from config import SCREEN_WIDTH, SCREEN_HEIGHT, SNAKE_SPEED, COLOR_BG, CELL_SIZE

def generate_random_food_position():
    max_cols = (SCREEN_WIDTH - CELL_SIZE) // CELL_SIZE
    max_rows = (SCREEN_HEIGHT - CELL_SIZE) // CELL_SIZE
    food_x = random.randint(0, max_cols) * CELL_SIZE
    food_y = random.randint(0, max_rows) * CELL_SIZE
    return (food_x, food_y)

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Змейка")
        self.clock = pygame.time.Clock()
        self.running = True
        self.food_position = generate_random_food_position()
        print("Координаты еды:", self.food_position)

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            self.screen.fill(COLOR_BG)
            pygame.display.flip()
            self.clock.tick(SNAKE_SPEED)
        pygame.quit()