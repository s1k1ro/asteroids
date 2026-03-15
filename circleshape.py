import pygame

# Base class for game objects
class CircleShape(pygame.sprite.Sprite): #new CircleShape class that inherity from sptire to represent objects in our game that are treated as circles
    def __init__(self, x, y, radius): 
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()
        #extends the sptire clas to store three addition attribute specific to our game
        self.position = pygame.Vector2(x,y)
        self.velocity = pygame.Vector2(0,0)
        self.radius = radius
    
    def collides_with(self,other): #function to check for collision
        distance = self.position.distance_to(other.position) #check distance between two vector2 points 
        if distance <= self.radius + other.radius: #if r1+r2 > distance then collides
            return True
        else:
            return False

    def draw(self,screen):
        #must override
        pass
        
    
    def update(self,dt):
        #must override
        pass