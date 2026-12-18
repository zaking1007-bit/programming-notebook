import pygame

TILE_SIZE = 48

MAP = [
    ["grass", "grass", "forest", "grass", "water", "water"],
    ["grass", "forest", "forest", "grass", "water", "water"],
    ["grass", "grass", "grass", "hill", "grass", "grass"],
    ["water", "grass", "grass", "grass", "forest", "grass"],
]

TERRAIN_COLORS = {
    "grass": (96, 160, 82),
    "forest": (35, 105, 58),
    "hill": (150, 130, 85),
    "water": (55, 120, 190),
}


def main():
    pygame.init()

    columns = len(MAP[0])
    rows = len(MAP)
    screen = pygame.display.set_mode(
        (columns * TILE_SIZE, rows * TILE_SIZE)
    )
    pygame.display.set_caption("Civilization Simulator - Map Demo")
    clock = pygame.time.Clock()

    selected_tile = None
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = event.pos
                column = mouse_x // TILE_SIZE
                row = mouse_y // TILE_SIZE
                selected_tile = (column, row)

        screen.fill((25, 30, 35))

        for row, terrain_row in enumerate(MAP):
            for column, terrain in enumerate(terrain_row):
                tile_rect = pygame.Rect(
                    column * TILE_SIZE,
                    row * TILE_SIZE,
                    TILE_SIZE,
                    TILE_SIZE,
                )

                pygame.draw.rect(
                    screen,
                    TERRAIN_COLORS[terrain],
                    tile_rect,
                )
                pygame.draw.rect(screen, (35, 45, 40), tile_rect, 1)

        if selected_tile is not None:
            column, row = selected_tile
            selected_rect = pygame.Rect(
                column * TILE_SIZE,
                row * TILE_SIZE,
                TILE_SIZE,
                TILE_SIZE,
            )
            pygame.draw.rect(screen, (255, 220, 80), selected_rect, 3)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()