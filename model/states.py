from enum import Enum, auto


class BoardState(Enum):
    WON = auto()
    LOST = auto()
    ONGOING = auto()


class CellState(Enum):
    OPENED = auto()
    CLOSED = auto()
    FLAGGED = auto()


