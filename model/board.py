import random
from model.states import CellState, BoardState


class Cell:
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.is_mined = False
        self.is_clicked = False
        self.cell_state = CellState.CLOSED
        self.mines_around = 0


    def open(self):
        if self.cell_state == CellState.CLOSED:
            self.cell_state = CellState.OPENED

    def toggle_flag(self):
        if self.cell_state == CellState.CLOSED:
            self.cell_state = CellState.FLAGGED
        elif self.cell_state == CellState.FLAGGED:
            self.cell_state = CellState.CLOSED


class Board:
    def __init__(self, rows, cols, mines):
        self.rows = rows
        self.cols = cols
        self.mines = mines
        self.status = BoardState.ONGOING


        self.cells = []

        for row in range(rows):
            line = []
            for col in range(cols):
                line.append(Cell(row, col))
            self.cells.append(line)

        self.placing_mines()
        self.count_mines_around()

    def placing_mines(self):
        all_cells = []
        for line in self.cells:
            for cell in line:
                all_cells.append(cell)

        mined_cells = random.sample(all_cells, self.mines)
        for cell in mined_cells:
            cell.is_mined = True

    def find_cell_neighbors(self, cell):
        neighbors = []
        for nr in (-1, 0, 1):
            for nc in (-1, 0, 1):

                if nr == 0 and nc == 0:
                    continue

                nrow = cell.row + nr
                ncol = cell.col + nc
                if 0 <= nrow < self.rows and 0 <= ncol < self.cols:
                    neighbors.append(self.cells[nrow][ncol])
        return neighbors

    def count_mines_around(self):
        for row in range(self.rows):
            for col in range(self.cols):
                cell = self.cells[row][col]
                if cell.is_mined:
                    continue

                num_of_mines_around = 0
                for neighbor in self.find_cell_neighbors(cell):
                    if neighbor.is_mined:
                        num_of_mines_around += 1
                cell.mines_around = num_of_mines_around

    def open_empty_cells(self, cell):
        if cell.cell_state != CellState.CLOSED:
            return None
        cell.open()

        if cell.mines_around > 0 or cell.is_mined:
            return None
        for neighbor in self.find_cell_neighbors(cell):
            self.open_empty_cells(neighbor)
        return None

    def mark_all_mines_on_lost(self):
        for line in self.cells:
            for cell in line:
                if cell.is_mined:
                    cell.open()
    
    def mark_all_mines_on_won(self):
        for line in self.cells:
            for cell in line:
                if cell.is_mined:
                    cell.cell_state = CellState.FLAGGED

    def count_opened_safe_cells(self):
        count = 0
        for line in self.cells:
            for cell in line:
                if not cell.is_mined and cell.cell_state == CellState.OPENED:
                    count += 1
        return count

    def is_game_won(self):
        safe_cells = (self.rows * self.cols) - self.mines
        opened_cells = self.count_opened_safe_cells()
        return safe_cells == opened_cells

    def open_cell(self, cell):
        if self.status != BoardState.ONGOING or cell.cell_state != CellState.CLOSED:
            return
        self.open_empty_cells(cell)

        if cell.is_mined:
            cell.is_clicked = True
            self.status = BoardState.LOST
            self.mark_all_mines_on_lost()

        elif self.is_game_won():
            self.status = BoardState.WON
            self.mark_all_mines_on_won()
                

        