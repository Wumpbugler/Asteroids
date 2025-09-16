import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot




def main():
    
    pygame.init()
    print("Starting Asteroids!")

    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    rocks = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, rocks)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)
    destroyed = 0

    clock = pygame.time.Clock()
    dt = 0
    P1 = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))
    test = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    ohshit = AsteroidField()

    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)
        for rock in rocks:
            if P1.collide(rock):
                print("Game Over!")
                print(f"Asteroids Destroyed: {destroyed}")
                return
            for shot in shots:
                if shot.collide(rock):
                    rock.split()
                    shot.kill()
                    destroyed += 1

        

        
        #test += 1 
        #if test >=480: #prints fps
        #    print(f"{1/dt} fps")
        #    test = 0

        screen.fill((25, 0, 51))
        for obj in drawable:
            obj.draw(screen)
        

        pygame.display.flip() #Keep this last
        dt = clock.tick(60) / 1000
        
        




if __name__ == "__main__":
    main()
