import pygame #import pygame res
import sys
from logger import log_state, log_event #importlogger function from logger.py
from constants import * #SCREEN_WIDTH,SCREEN_HEIGHT, PLAYER_RADIUS, LINE_WIDTH #import consants
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init() #initialise pygame
    Clock = pygame.time.Clock() #new clock object
    dt = 0 #set variable for delta time
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) #get a new instance of a gui window
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)  
    
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()

    shots = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)



    player = Player((SCREEN_WIDTH/2),(SCREEN_HEIGHT/2))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    

    
    while True: #infinite game loop
        log_state() #calling log state function
        
        for event in pygame.event.get(): #pygame event queue for loop
            if event.type == pygame.QUIT: #check if user has closed then windw and if they do exit game loop make sure the x button closes window
                return 
            
        
        screen.fill("black")
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
        for item in drawable:
            item.draw(screen)
        pygame.display.flip()
        #call .tick method on clock
        dt = Clock.tick(60)/1000 #assign to dt and diving by1000 to convert from milliseconds

if __name__ == "__main__":
    main()
