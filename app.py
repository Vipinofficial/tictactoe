import asyncio
import platform
import sys
from typing import Optional

import pygame

# Initialize Pygame
pygame.init()

# Constants
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600
CELL_SIZE = WINDOW_WIDTH // 3
LINE_WIDTH = 15
CIRCLE_RADIUS = CELL_SIZE // 3
CIRCLE_WIDTH = 15
CROSS_WIDTH = 25
BOARD_BG_COLOR = (28, 170, 156)
LINE_COLOR = (23, 145, 135)
CIRCLE_COLOR = (239, 231, 200)
CROSS_COLOR = (66, 66, 66)
WIN_LINE_COLOR = (255, 0, 0)
FPS = 60

# Screen setup
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('Tic Tac Toe')
clock = pygame.time.Clock()

# Board representation: 0-empty, 1-X, 2-O
board = [[0, 0, 0] for _ in range(3)]

current_player = 1  # 1 for X, 2 for O

def draw_board():
    # Draw grid lines
    for i in range(1, 3):
        # Horizontal lines
        pygame.draw.line(screen, LINE_COLOR, (0, i * CELL_SIZE), (WINDOW_WIDTH, i * CELL_SIZE), LINE_WIDTH)
        # Vertical lines
        pygame.draw.line(screen, LINE_COLOR, (i * CELL_SIZE, 0), (i * CELL_SIZE, WINDOW_HEIGHT), LINE_WIDTH)

def draw_marks():
    for row in range(3):
        for col in range(3):
            if board[row][col] == 1:  # X
                # Draw X
                start_x = col * CELL_SIZE + CELL_SIZE // 2 - 50
                end_x = col * CELL_SIZE + CELL_SIZE // 2 + 50
                start_y = row * CELL_SIZE + CELL_SIZE // 2 - 50
                end_y = row * CELL_SIZE + CELL_SIZE // 2 + 50
                pygame.draw.line(screen, CROSS_COLOR, (start_x, start_y), (end_x, end_y), CROSS_WIDTH)
                pygame.draw.line(screen, CROSS_COLOR, (start_x, end_y), (end_x, start_y), CROSS_WIDTH)
            elif board[row][col] == 2:  # O
                # Draw O
                center_x = col * CELL_SIZE + CELL_SIZE // 2
                center_y = row * CELL_SIZE + CELL_SIZE // 2
                pygame.draw.circle(screen, CIRCLE_COLOR, (center_x, center_y), CIRCLE_RADIUS, CIRCLE_WIDTH)

def draw_win_line(win_coords):
    if win_coords:
        start_pos = win_coords[0]
        end_pos = win_coords[1]
        pygame.draw.line(screen, WIN_LINE_COLOR, start_pos, end_pos, LINE_WIDTH * 2)

def check_winner():
    # Check rows, columns, and diagonals
    lines = [
        # Rows
        [(0,0),(0,1),(0,2)],
        [(1,0),(1,1),(1,2)],
        [(2,0),(2,1),(2,2)],
        # Columns
        [(0,0),(1,0),(2,0)],
        [(0,1),(1,1),(2,1)],
        [(0,2),(1,2),(2,2)],
        # Diagonals
        [(0,0),(1,1),(2,2)],
        [(0,2),(1,1),(2,0)]
    ]
    for line in lines:
        a, b, c = line
        if board[a[0]][a[1]] == board[b[0]][b[1]] == board[c[0]][c[1]] != 0:
            # Return line coordinates for win line
            start = (a[1] * CELL_SIZE + CELL_SIZE // 2, a[0] * CELL_SIZE + CELL_SIZE // 2)
            end = (c[1] * CELL_SIZE + CELL_SIZE // 2, c[0] * CELL_SIZE + CELL_SIZE // 2)
            return (start, end)
    # Check for draw
    if all(board[row][col] != 0 for row in range(3) for col in range(3)):
        return "draw"
    return None

def handle_click(pos):
    global current_player
    row = pos[1] // CELL_SIZE
    col = pos[0] // CELL_SIZE
    if 0 <= row < 3 and 0 <= col < 3 and board[row][col] == 0:
        board[row][col] = current_player
        current_player = 3 - current_player  # Switch 1<->2

def reset_game():
    global board, current_player
    board = [[0, 0, 0] for _ in range(3)]
    current_player = 1

def setup():
    pass  # Initialization done outside

def update_loop():
    global screen
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left click
                winner = check_winner()
                if winner is None:
                    handle_click(event.pos)
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                reset_game()

    winner = check_winner()
    screen.fill(BOARD_BG_COLOR)
    draw_board()
    draw_marks()
    if winner and winner != "draw":
        draw_win_line(winner)
    elif winner == "draw":
        # Draw text for draw (simple, using pygame font)
        font = pygame.font.Font(None, 74)
        text = font.render("Draw!", True, (255, 255, 0))
        text_rect = text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
        screen.blit(text, text_rect)

    # Display current player
    font = pygame.font.Font(None, 36)
    player_text = "X's turn" if current_player == 1 else "O's turn"
    if winner and winner != "draw":
        player_text = "X wins!" if board[0][0] == 1 and winner else "O wins!"
    elif winner == "draw":
        player_text = "Draw! Press R to restart"
    else:
        player_text += " | Press R to restart"
    text = font.render(player_text, True, (255, 255, 255))
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(FPS)

async def main():
    setup()
    while True:
        update_loop()
        await asyncio.sleep(1.0 / FPS)

if platform.system() == "Emscripten":
    asyncio.ensure_future(main())
else:
    if __name__ == "__main__":
        asyncio.run(main())
