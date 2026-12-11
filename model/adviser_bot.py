class AdviserBot:
    def __init__(self, board):
        self.board = board
        self.known_mines = set()
        self.safe_cells = set()

    def find_mines(self):
        for line in self.board.cells:
            for cell in line:

                if cell.cell_state != "opened" or cell.mines_around == 0:
                    continue

                cell_neighbors = self.board.find_cell_neighbors(cell)

                closed_neighbors = []
                for neighbor in cell_neighbors:
                    if neighbor.cell_state != "opened":
                        closed_neighbors.append(neighbor)

                if len(closed_neighbors) == cell.mines_around:
                    for mine in closed_neighbors:
                        self.known_mines.add(mine)

    def find_safe_cells(self):
        self.find_mines()
        for line in self.board.cells:
            for cell in line:
                if cell.cell_state != "opened" or cell.mines_around == 0:
                    continue

                cell_neighbors = self.board.find_cell_neighbors(cell)

                known_mines_around = 0
                for neighbor in cell_neighbors:
                    if neighbor in self.known_mines:
                        known_mines_around += 1
                if known_mines_around == cell.mines_around:
                    for neighbor in cell_neighbors:
                        if neighbor.cell_state != "opened" and neighbor not in self.known_mines:
                            self.safe_cells.add(neighbor)




