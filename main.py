import pygame
from constants import *



def main():
    
    pygame.init()
    print("Starting Asteroids!")

    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    if pygame.init() == True:
        print("pygame initialized")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill((25, 0, 51))

        





        pygame.display.flip() #Keep this last



if __name__ == "__main__":
    main()
