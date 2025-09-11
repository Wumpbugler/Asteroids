import pygame
from constants import *
from player import Player




def main():
    
    pygame.init()
    print("Starting Asteroids!")

    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    clock = pygame.time.Clock()
    dt = 0
    P1 = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))
    test = 0

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        P1.update(dt)

        

        
        #test += 1 
        #if test >=480: #prints fps
        #    print(f"{1/dt} fps")
        #    test = 0

        screen.fill((25, 0, 51))
        P1.draw(screen)

        pygame.display.flip() #Keep this last
        dt = clock.tick(60) / 1000
        
        




if __name__ == "__main__":
    main()
