import pygame

class TileMap:
    def __init__(self, tile_file, tile_size, level_data):
        self.tile_img_orig = pygame.image.load(tile_file).convert_alpha()
        self.tile_size = tile_size
        self.level_data = level_data

    def draw(self, surface):
        tile = pygame.transform.scale(self.tile_img_orig, (self.tile_size, self.tile_size))
        for y, row in enumerate(self.level_data):
            for x, t in enumerate(row):
                if t == "#":
                    surface.blit(tile, (x * self.tile_size, y * self.tile_size))
