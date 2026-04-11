import pygame #import pygame res
import sys
from logger import log_state, log_event #importlogger function from logger.py
from constants import * #SCREEN_WIDTH,SCREEN_HEIGHT, PLAYER_RADIUS, LINE_WIDTH #import consants
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from gamestate import GameState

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
    game_state = GameState()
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
             # Check for key presses specifically when Game Over is active
            if event.type == pygame.KEYDOWN and game_state.game_over:
                if event.key == pygame.K_r:
                    game_state.restart()
                    for a in asteroids:
                        a.kill()
                    player.position = pygame.Vector2(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
                    player.velocity = pygame.Vector2(0,0)
                elif event.key == pygame.K_q:
                    return # Exit the game loop
                    
    
                
        screen.fill("black")
            # 2. Modify the logic so the game "freezes" while on the death screen
        if not game_state.game_over:
            updatable.update(dt)
            # ... put all your collision checks and movement inside this IF ...
            # This stops asteroids from moving or hitting you while you're dead!            
        
        
            if player.invulnerable_timer <=0: #only check if we aren't a ghost
                for asteroid in asteroids:
                    if asteroid.collides_with(player):
                        log_event("player_hit")
                        if game_state.lose_life(): #if game_state.lose_life() == True
                            print("Game Over!")
                        else:
                            #Reset olayer to the middle of the screen
                            player.position = pygame.Vector2(SCREEN_WIDTH/2, SCREEN_HEIGHT/2) 
                            #Stop any movement the player had
                            player.velocity = pygame.Vector2(0,0)
                            player.invulnerable_timer = 2.0 #invulnerable for 2 seconds
            for asteroid in asteroids:
                for shot in shots:
                    if asteroid.collides_with(shot):
                        log_event("asteroid_shot")
                        asteroid.split()
                        shot.kill()
                        game_state.add_score(100)
        for item in drawable:
            item.draw(screen)


        game_state.draw(screen)

        pygame.display.flip()
        #call .tick method on clock
        dt = Clock.tick(60)/1000 #assign to dt and diving by1000 to convert from milliseconds

if __name__ == "__main__":
    main()
