import pygame
from player import Player
from tilemap import TileMap

class Game:
    def __init__(self):
        pygame.init()

    def main(self):
        screen = pygame.display.set_mode((1024, 768), pygame.RESIZABLE)
        pygame.display.set_caption("Platformer Template")
        clock = pygame.time.Clock()
        run = True

        tile_size = 64
        level_data = [
            "########################",
            "#......................#",
            "#......................#",
            "#....#####.............#",
            "#......................#",
            "#............#####.....#",
            "#......................#",
            "#....#####.............#",
            "#......................#",
            "#............#####.....#",
            "#......................#",
            "########################"
        ]

        tilemap = TileMap("tile1.png", tile_size, level_data)
        p1 = Player(2*tile_size, 2*tile_size, tile_size)
        player_img = pygame.image.load("player.png").convert_alpha()

        while run:
            screen.fill((135, 206, 235))  
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False

            keys = pygame.key.get_pressed()
            p1.movement(keys, tilemap.level_data, tile_size)
            tilemap.draw(screen)
            p1.draw(display=screen, img=player_img, tile_size=tile_size)

            pygame.display.flip()
            clock.tick(60)

        pygame.quit()

Game().main()
