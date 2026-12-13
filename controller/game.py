import pygame as pg
from const import *
from model.states import BoardState, CellState
from view.buttons import Buttons
from view.board_view import BoardDraw
from view.screen_view import ScreenDraw
from model.board import Board
from model.timer import Timer
from model.stats import Stats
from model.adviser_bot import AdviserBot
from controller.screen_state import ScreenState


class Game:
    def __init__(self):
        pg.init()
        pg.display.set_caption("Сапёрность")

        self.screen = pg.display.set_mode((WIDTH, HEIGHT))
        self.clock = pg.time.Clock()
        self.game_stats = Stats()
        self.game_timer = Timer()
        self.buttons = Buttons()
        self.screen_draw = ScreenDraw(self.screen, self)
        self.current_board = None
        self.current_board_view = None
        self.adviser_bot = None

        self.is_running = True
        self.no_safe_move = False

        self.screen_state = ScreenState.MENU

        self.cur_diff = BOARD_EASY

        # ЗВУКИ
        self.sound_cell_click = pg.mixer.Sound("Sounds/cellClick.wav")
        self.sound_cell_click.set_volume(CELL_SOUND_VOLUME)
        
        self.sound_flag_placement = pg.mixer.Sound("Sounds/flagPlacement.wav")
        self.sound_flag_placement.set_volume(CELL_SOUND_VOLUME)

        self.sound_boom = pg.mixer.Sound("Sounds/boom.wav")
        self.sound_boom.set_volume(BOOM_SOUND_VOLUME)

        self.new_game()


    def new_game(self):
        self.current_board = Board(self.cur_diff[0], self.cur_diff[1], self.cur_diff[3])
        self.adviser_bot = AdviserBot(self.current_board, HINTS_AMOUNT)
        self.current_board_view = BoardDraw(self.current_board,
                                            self.cur_diff[2],
                                            self.adviser_bot)
        self.no_safe_move = False
        self.game_timer.reset()

    def update(self, dt):
        if (self.screen_state == ScreenState.GAME
                and self.current_board.status == BoardState.ONGOING):
            self.game_timer.update(dt)

    def run(self):
        while self.is_running:
            dt = self.clock.tick(FPS)
            self.handle_events()
            self.update(dt)
            self.screen_draw.draw()
            pg.display.flip()
        pg.quit()

    def click_menu(self, pos):
        if self.buttons.exit.click(pos):
            self.is_running = False
        elif self.buttons.play.click(pos):
            self.screen_state = ScreenState.GAME
        elif self.buttons.statistics.click(pos):
            self.screen_state = ScreenState.STATISTICS
        elif self.buttons.switch_difficulty_EASY.click(pos):
            if self.cur_diff == BOARD_EASY:
                self.cur_diff = BOARD_MEDIUM
            elif self.cur_diff == BOARD_MEDIUM:
                self.cur_diff = BOARD_HARD
            else:
                self.cur_diff = BOARD_EASY
            self.new_game()

    def click_game(self, pos):
        if self.buttons.back_menu.click(pos):
            self.screen_state = ScreenState.MENU

        elif (self.current_board.status == BoardState.ONGOING
              and self.buttons.hint.click(pos)):
            self.no_safe_move = not self.adviser_bot.get_hint()

        elif self.current_board.status == BoardState.ONGOING:
            cell_clicked = self.current_board_view.clicked_cell(pos)
            if cell_clicked:
                self.game_timer.start()
                self.no_safe_move = False
                was_closed = True

                if cell_clicked.cell_state != CellState.CLOSED:
                    was_closed = False
                    
                self.current_board.open_cell(cell_clicked)

                if self.current_board.status == BoardState.LOST:
                    self.sound_boom.play()
                    self.game_timer.stop()

                elif was_closed:
                    self.sound_cell_click.play()

                count_opened_safe_cells = self.current_board.count_opened_safe_cells()

                if self.current_board.status == BoardState.WON:
                    self.game_timer.stop()
                
                if self.current_board.status != BoardState.ONGOING:
                    if self.cur_diff == BOARD_EASY:
                        diff_name = "EASY"
                    elif self.cur_diff == BOARD_MEDIUM:
                        diff_name = "MEDIUM"
                    else:
                        diff_name = "HARD"
                    self.game_stats.update_stats(self.current_board.status,
                        count_opened_safe_cells,
                        diff_name,
                        self.game_timer.timer)
        elif self.buttons.restart_game.click(pos):
            self.new_game()

    def click_stats(self, pos):
        if self.buttons.back_menu.click(pos):
            self.screen_state = ScreenState.MENU

    def right_click(self, pos):
        cell = self.current_board_view.clicked_cell(pos)
        if cell:
            if cell.cell_state != CellState.OPENED:
                self.sound_flag_placement.play()
            self.game_timer.start()
            cell.toggle_flag()

    def handle_events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.is_running = False

            if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                if self.screen_state == ScreenState.MENU:
                    self.click_menu(event.pos)
                elif self.screen_state == ScreenState.GAME:
                    self.click_game(event.pos)
                elif self.screen_state == ScreenState.STATISTICS:
                    self.click_stats(event.pos)
            elif event.type == pg.MOUSEBUTTONDOWN and event.button == 3:
                if (self.screen_state == ScreenState.GAME and
                        self.current_board.status == BoardState.ONGOING):
                    self.right_click(event.pos)
