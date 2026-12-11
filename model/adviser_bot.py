class AdviserBot:
    def __init__(self, board):
        self.board = board
        self.known_mines = set()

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




