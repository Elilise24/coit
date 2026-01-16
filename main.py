import pygame

pygame.init()
myVector = pygame.math.Vector2
HEIGHT = 450
WITH = 400
ACC =  0.5
FRIC = -0.12
FPS = 60

COORDINATE = (WITH, HEIGHT)

FramePerSec = pygame.time.Clock()
displaySurface = pygame.display.set_mode(COORDINATE)
pygame.display.set_caption("Platformer")

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.surf = pygame.Surface((30, 30))
        self.surf.fill((128, 255, 40))
        self.rect = self.surf.get_rect(center = (10, 420))

        self.pos = myVector((10, 385))
        self.pos = myVector(0, 0)
        self.pos = myVector(0,0)

    def move(self):
        self.acc = myVector(0, 0.5)
        pressed_keys= pygame.key.get_pressed()

        if pressed_keys[pygame.K_LEFT]:
            self.acc.x = -ACC

        if pressed_keys[pygame.K_RIGHT]:
            self.acc.x = ACC
        
        self.acc.x += self.vel.x * FRIC
        self.vel += self.acc
        self.pos += self.vel + .5 * self.acc