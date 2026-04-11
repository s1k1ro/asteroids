import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS,LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS
from shot import Shot
class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x,y,PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown_timer = 0
        self.invulnerable_timer = 0 
    
    def rotate(self,dt): #rotate method define
        self.rotation += (PLAYER_TURN_SPEED * dt)

    def move(self,dt):
        unit_vector = pygame.Vector2(0,1) #start with a unit vector pointing straight down from (0,0) to (0,1)
        rotated_vector = unit_vector.rotate(self.rotation)#rotate the vector by the players rotation so its poitint in the same direction as player
        roated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt #multiply vector by PLAYER_SPEED *dt so that the vector is the length the player should move dring this frame
        self.position += roated_with_speed_vector #add the vector to the players positon
    
    def shoot(self):
        if self.shot_cooldown_timer > 0:
            return
        else:
            self.shot_cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
        bullet = Shot(self.position.x, self.position.y)
        bullet_velocity = pygame.Vector2(0,1)
        bullet_velocity_rotated = bullet_velocity.rotate(self.rotation)
        bullet_rotated_speed = bullet_velocity_rotated * PLAYER_SHOOT_SPEED
        bullet.velocity = bullet_rotated_speed

    
    
    def update(self,dt):
        keys = pygame.key.get_pressed()
        self.shot_cooldown_timer -= dt

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_SPACE]:
            self.shoot()     
        if self.invulnerable_timer > 0:
            self.invulnerable_timer -= dt #count down by delta time(per frame)
        self.wrap_position() #after moving check if we need to wrap          

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self,screen):
        if self.invulnerable_timer > 0:
            if self.invulnerable_timer % 0.2 > 0.1: #only draw if the time is even (for flickering effect)
                return #skip the drawing
        pygame.draw.polygon(screen, "white", self.triangle(),LINE_WIDTH)
