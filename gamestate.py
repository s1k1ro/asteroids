import pygame
from constants import *

class GameState:
    def __init__(self):
        # This runs once when you create game_state = GameState()
        self.score = 0  # We store the score as an integer starting at 0
        self.lives = 3   # We start the player with 3 lives
        self.font = pygame.font.Font(None, 36)
        self.big_font = pygame.font.Font(None, 72)
        self.game_over = False #Track if game is currently over
    
     # This handles all the "drawing" logic for our game's UI
    def draw(self, screen):
        #Render converts the text string into a drawable image (surface)
        # True mean :anti-aliasing" (smoth edges), "white" is the colr
        score_surf = self.font.render(f"Score: {self.score}", True, "white")
        lives_surf = self.font.render(f"Lives: {self.lives}", True, "white")
        #blit draws the surface onto the screen at (x,y) coordinates
        #(10,10) is the top-left corner
        screen.blit(score_surf, (10,10))
        screen.blit(lives_surf, (10,40)) #10,40 is 30px belwo score

        if self.game_over:
            death_surf = self.big_font.render("YOU DIED", True, (255, 0 , 0))
            retry_surf = self.font.render("Press R to Restart or Q to quit", True, "white")
            screen.blit(death_surf, (SCREEN_WIDTH/2 - death_surf.get_width()/2, SCREEN_HEIGHT/2 -50))
            screen.blit(retry_surf, (SCREEN_WIDTH/2 - retry_surf.get_width()/2, SCREEN_HEIGHT/2 + 20))

    def lose_life(self): #This method updates the data when player gets hit
        self.lives -= 1
        if self.lives <= 0:
            self.game_over = True
            return True
        return False
        #return True if we are out of lives, False otherwise
        #THis tell main.py to trigger when a Game Over
        

    def add_score(self, amount): #A simple helper method to increase the score
        self.score += amount

    def restart(self):
        self.score = 0 
        self.lives = 3
        self.game_over = False
