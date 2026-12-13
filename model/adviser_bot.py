from model.states import CellState


class AdviserBot:
    def __init__(self, board, hints_amount):
        self.board = board
        self.known_mines = set()
        self.safe_cells = set()
        self.shown_mines = set()
        self.shown_safe_cells = set()
        self.hints_left = hints_amount

    def find_mines(self):
        for line in self.board.cells:
            for cell in line:

                if cell.cell_state != CellState.OPENED or cell.mines_around == 0:
                    continue

                cell_neighbors = self.board.find_cell_neighbors(cell)

                closed_neighbors = []
                for neighbor in cell_neighbors:
                    if neighbor.cell_state != CellState.OPENED:
                        closed_neighbors.append(neighbor)

                if len(closed_neighbors) == cell.mines_around:
                    for mine in closed_neighbors:
                        self.known_mines.add(mine)

    def find_safe_cells(self):
        self.find_mines()
        for line in self.board.cells:
            for cell in line:
                if cell.cell_state != CellState.OPENED or cell.mines_around == 0:
                    continue

                cell_neighbors = self.board.find_cell_neighbors(cell)

                known_mines_around = 0
                for neighbor in cell_neighbors:
                    if neighbor in self.known_mines:
                        known_mines_around += 1
                if known_mines_around == cell.mines_around:
                    for neighbor in cell_neighbors:
                        if neighbor.cell_state != CellState.OPENED and neighbor not in self.known_mines:
                            self.safe_cells.add(neighbor)

    def get_hint(self):
        if self.hints_left <= 0:
            return False

        self.find_safe_cells()

        for cell in self.safe_cells:
            if cell.cell_state == CellState.CLOSED and cell not in self.shown_safe_cells:
                self.shown_safe_cells.add(cell)
                self.hints_left -= 1
                return True

        for cell in self.known_mines:
            if cell not in self.shown_mines:
                self.shown_mines.add(cell)
                self.hints_left -= 1
                return True

        return False


