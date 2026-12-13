import pygame as pg
from const import *
from model.states import CellState


class BoardDraw:
    def __init__(self, board, cell_size, adviser_bot):
        self.board = board
        self.adviser_bot = adviser_bot
        self.cell_size = cell_size
        self.x = (WIDTH - self.board.cols * cell_size) // 2
        self.y = (HEIGHT - self.board.rows * cell_size) // 2

        self.flag_image = pg.image.load("Images/FLAG.png").convert_alpha()
        self.flag_image = pg.transform.scale(self.flag_image,
                                        (cell_size - STEP_FOR_FLAG_IMAGE,
                                              cell_size - STEP_FOR_FLAG_IMAGE))
        
        self.font = pg.font.SysFont("Arial Black", cell_size // 2)

    def get_cell_rect(self, cell):
        cell_x = self.x + cell.col * self.cell_size
        cell_y = self.y + cell.row * self.cell_size
        cell_rect_inv = pg.Rect(cell_x, cell_y, self.cell_size, self.cell_size)
        return cell_rect_inv

    def clicked_cell(self, pos):
        x, y = pos
        col = (x - self.x) // self.cell_size
        row = (y - self.y) // self.cell_size

        if 0 <= row < self.board.rows and 0 <= col < self.board.cols:
            return self.board.cells[row][col]
        return None

    def draw_cell(self, screen, cell):
        rowcol_sum = cell.row + cell.col
        cell_rect = self.get_cell_rect(cell)
        
        if cell.cell_state == CellState.OPENED and cell.is_mined:
            if cell.is_clicked:
                cell_color = COLOR_MINE_CELL_TOUCHED
            else:
                cell_color = COLOR_MINE_CELL

        elif cell.cell_state == CellState.OPENED:
            if cell.mines_around == 0:
                cell_color = COLOR_OPENED_CELL_EMPTY
            else:
                cell_color = COLOR_OPENED_CELL_NUMBER

        else:
            mouse_pos = pg.mouse.get_pos()
            is_cursor_above_cell = cell_rect.collidepoint(mouse_pos)
            if rowcol_sum % 2 != 0:
                if is_cursor_above_cell:
                    cell_color = COLOR_CLOSED_CELL_LIGHT_CURSOR
                else:
                    cell_color = COLOR_CLOSED_CELL_LIGHT
            else:
                if is_cursor_above_cell:
                    cell_color = COLOR_CLOSED_CELL_DARK_CURSOR
                else:
                    cell_color = COLOR_CLOSED_CELL_DARK

        cell_rect_vis = cell_rect.inflate(-2, -2)
        pg.draw.rect(screen, cell_color, cell_rect_vis, border_radius=CELL_RADIUS)
        
        if (cell.cell_state == CellState.OPENED
                and cell.mines_around > 0
                and not cell.is_mined):
            text = self.font.render(str(cell.mines_around),
                                    True,
                                    COLOR_CELL_NUMS[cell.mines_around])
            text_rect = text.get_rect(center=cell_rect.center)
            screen.blit(text, text_rect)

        if cell.cell_state == CellState.FLAGGED:
            flag_rect = self.flag_image.get_rect(center=cell_rect_vis.center)
            screen.blit(self.flag_image, flag_rect)

        if cell in self.adviser_bot.shown_mines:
            pg.draw.rect(screen,
                COLOR_HINT_MINE,
                cell_rect_vis,
                3,
                border_radius=CELL_RADIUS)
        if (cell in self.adviser_bot.shown_safe_cells
                and cell.cell_state != CellState.OPENED):
            pg.draw.rect(screen,
                COLOR_HINT_SAFE,
                cell_rect_vis,
                3,
                border_radius=CELL_RADIUS)

    def draw(self, screen):
        for line in self.board.cells:
            for cell in line:
                self.draw_cell(screen, cell)