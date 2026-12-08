import pygame as pg
import getpass
from const import *
from ui import *
from view.board_view import BoardDraw
from model.board import Board
from model.timer import Timer
from model.stats import Stats



def format_time(time):
    if time == None:
        return "_.___"
    else:
        return f"{time / 1000:.3f}"


class Game:
    def __init__(self):
        pg.init()
        pg.display.set_caption("Сапёрность")

        self.screen = pg.display.set_mode((WIDTH, HEIGHT))
        self.clock = pg.time.Clock()
        self.game_stats = Stats()
        self.game_timer = Timer()
        self.is_running = True

        self.screen_state = "menu" # "menu", "statistics", "game"
        self.game_screen_state = "ongoing" # "ongoing", "lost", "won"

        self.cur_diff = BOARD_EASY
        
        self.overlay = pg.Surface((WIDTH, HEIGHT))
        self.overlay.fill(COLOR_DARKENING_BG)
        self.overlay.set_alpha(120)

        self.timer_plate = pg.Rect(0, 0, 260, 60)
        self.timer_plate.bottomleft = (20, HEIGHT - 20)

        self.statistics_plate = pg.Rect(0, 0, 550, 650)
        self.statistics_plate.center = (WIDTH // 2, HEIGHT // 2)

        self.timer_font = pg.font.SysFont("Comic Sans MS", 28)
        self.statistics_font = pg.font.SysFont("Comic Sans MS", 24)

        # ЗВУКИ
        self.sound_cell_click = pg.mixer.Sound("Sounds/cellClick.wav")
        self.sound_cell_click.set_volume(CELL_SOUND_VOLUME)
        
        self.sound_flag_placement = pg.mixer.Sound("Sounds/flagPlacement.wav")
        self.sound_flag_placement.set_volume(CELL_SOUND_VOLUME)

        self.sound_main_button = pg.mixer.Sound("Sounds/select.wav")
        self.sound_main_button.set_volume(BUTTON_SOUND_VOLUME)

        self.sound_back_button = pg.mixer.Sound("Sounds/deSelect.wav")
        self.sound_back_button.set_volume(BUTTON_SOUND_VOLUME)

        self.sound_boom = pg.mixer.Sound("Sounds/boom.wav")
        self.sound_boom.set_volume(BOOM_SOUND_VOLUME)


        # КНОПКИ
        self.button_play = Button((WIDTH - 250) // 2, 300, 250, 80, 
                            "ИГРАТЬ",
                            COLOR_BLACK_FONT,
                            COLOR_PLAY_BUTTON,
                            pg.font.SysFont("Comic Sans MS", 34),
                            sound=self.sound_main_button
                            )
        self.button_statistics = Button((WIDTH - 200) // 2, 410, 200, 65, 
                            "статистика",
                            COLOR_BLACK_FONT,
                            COLOR_STATISTICS_BUTTON,
                            pg.font.SysFont("Comic Sans MS", 28),
                            sound=self.sound_main_button
                            )
        self.button_exit = Button((WIDTH - 160) // 2, 600, 160, 40, 
                            "ВЫХОД",
                            COLOR_BLACK_FONT,
                            COLOR_EXIT_BUTTON,
                            pg.font.SysFont("Comic Sans MS", 18)
                            )
        self.button_back_menu = Button(20, 20, 120, 60,
                            "< Меню",
                            COLOR_BLACK_FONT,
                            COLOR_BACK_BUTTON,
                            pg.font.SysFont("Comic Sans MS", 28, True),
                            sound=self.sound_back_button
                            )
        self.button_restart_game = Button((WIDTH - 200) // 2, 500, 200, 65,
                            "НОВАЯ ИГРА",
                            COLOR_BLACK_FONT,
                            COLOR_RESTART_BUTTON_BG,
                            pg.font.SysFont("Comic Sans MS", 28, True),
                            sound=self.sound_main_button
                            )
        self.button_switch_difficulty_EASY = Button(785, 315, 300, 50, "Сложность: ЛЕГКАЯ", COLOR_BLACK_FONT, COLOR_OPENED_CELL_EMPTY, pg.font.SysFont("Comic Sans MS", 22, True), sound=self.sound_main_button)
        self.button_switch_difficulty_MEDIUM = Button(785, 315, 300, 50, "Сложность: СРЕДНЯЯ", COLOR_BLACK_FONT, COLOR_OPENED_CELL_EMPTY, pg.font.SysFont("Comic Sans MS", 22, True), sound=self.sound_main_button)
        self.button_switch_difficulty_HARD = Button(785, 315, 300, 50, "Сложность: СЛОЖНАЯ", COLOR_BLACK_FONT, COLOR_OPENED_CELL_EMPTY, pg.font.SysFont("Comic Sans MS", 22, True), sound=self.sound_main_button)

        # КАРТИНКИ
        self.bg_image_1 = pg.image.load("Images/MENU_BG.png")

        self.game_name_image = pg.image.load("Images/GAME_NAME.png").convert_alpha()
        self.game_name_image = pg.transform.smoothscale(self.game_name_image, (600, 200))
        self.game_name_rect = self.game_name_image.get_rect(midbottom=(WIDTH // 2, self.button_play.rect.top - 60))

        self.wasted_image = pg.image.load("Images/WASTED.png").convert_alpha()
        self.wasted_image = pg.transform.scale(self.wasted_image, (WIDTH, HEIGHT))

        self.mission_passed_image = pg.image.load("Images/PASSED(won).png").convert_alpha()
        self.mission_passed_image = pg.transform.scale(self.mission_passed_image, (696, 204))
        self.mission_passed_rect = self.mission_passed_image.get_rect(center=(WIDTH // 2, HEIGHT // 2))

        self.new_game()

    def new_game(self):
        self.current_board = Board(self.cur_diff[0], self.cur_diff[1], self.cur_diff[3])
        self.current_board_view = BoardDraw(self.current_board, self.cur_diff[2])
        self.game_screen_state = "ongoing"
        self.game_timer.reset()


    def handle_events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.is_running = False

            if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                if self.screen_state == "menu":
                    if self.button_exit.click(event.pos):
                        self.is_running = False
                    elif self.button_play.click(event.pos):
                        self.screen_state = "game"
                    elif self.button_statistics.click(event.pos):
                        self.screen_state = "statistics"
                    elif self.button_switch_difficulty_EASY.click(event.pos):
                        if self.cur_diff == BOARD_EASY:
                            self.cur_diff = BOARD_MEDIUM
                        elif self.cur_diff == BOARD_MEDIUM:
                            self.cur_diff = BOARD_HARD
                        else:
                            self.cur_diff = BOARD_EASY
                        self.new_game()

                elif self.screen_state == "game":
                    if self.button_back_menu.click(event.pos):
                        self.screen_state = "menu"
                    elif self.game_screen_state == "ongoing":
                        cell_clicked = self.current_board_view.clicked_cell(event.pos)
                        if cell_clicked:
                            self.game_timer.start()
                            was_closed = True

                            if cell_clicked.cell_state != "closed":
                                was_closed = False
                            self.current_board.open_empty_cells(cell_clicked)

                            if cell_clicked.is_mined == True and cell_clicked.cell_state == "opened":
                                self.sound_boom.play()
                                cell_clicked.is_clicked = True
                                self.game_screen_state = "lost"
                                self.current_board.mark_all_mines_on_lost()
                                self.game_timer.stop()

                            elif was_closed:
                                self.sound_cell_click.play()
    
                            count_opened_safe_cells = self.current_board.count_opened_safe_cells()

                            if self.current_board.is_game_won():
                                self.game_screen_state = "won"
                                self.current_board.mark_all_mines_on_won()
                                self.game_timer.stop()
                            
                            if self.game_screen_state != "ongoing":
                                self.game_stats.update_stats(self.game_screen_state, count_opened_safe_cells, self.cur_diff, self.game_timer.timer)
                    
                    elif self.button_restart_game.click(event.pos):
                        self.new_game()
                    
                elif self.screen_state == "statistics":
                    if self.button_back_menu.click(event.pos):
                        self.screen_state = "menu"

            elif event.type == pg.MOUSEBUTTONDOWN and event.button == 3:
                if self.screen_state == "game" and self.game_screen_state == "ongoing":
                    cell = self.current_board_view.clicked_cell(event.pos)
                    if cell:
                        if cell.cell_state != "opened":
                            self.sound_flag_placement.play()
                        self.game_timer.start()
                        cell.toggle_flag()


    def draw(self):
        ...