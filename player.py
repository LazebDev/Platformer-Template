import pygame

class Player:
    def __init__(self, x, y, tile_size):
        self.x = x
        self.y = y
        self.width = tile_size
        self.height = tile_size
        self.speed = 5
        self.vel_y = 0
        self.jump_speed = -16
        self.gravity = 0.6
        self.on_ground = False

    def movement(self, keys, tiles, tile_size):
        dx = 0
        dy = 0

        if keys[pygame.K_a]:
            dx = -self.speed
        if keys[pygame.K_d]:
            dx = self.speed
        if keys[pygame.K_SPACE] and self.on_ground:
            self.vel_y = self.jump_speed
            self.on_ground = False
        self.vel_y += self.gravity
        dy += self.vel_y

        self.on_ground = False
        for y, row in enumerate(tiles):
            for x, t in enumerate(row):
                if t == "#":
                    rect = pygame.Rect(x*tile_size, y*tile_size, tile_size, tile_size)
                    if rect.colliderect(self.x + dx, self.y, self.width, self.height):
                        dx = 0
                    if rect.colliderect(self.x, self.y + dy, self.width, self.height):
                        if self.vel_y > 0:
                            dy = rect.top - self.y - self.height
                            self.vel_y = 0
                            self.on_ground = True
                        elif self.vel_y < 0:
                            dy = rect.bottom - self.y
                            self.vel_y = 0

        self.x += dx
        self.y += dy

    def draw(self, display, img, tile_size):
        img = pygame.transform.scale(img, (32, 68))
        display.blit(img, (self.x, self.y))
