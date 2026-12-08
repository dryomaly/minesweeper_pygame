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
        self.sound_main_button = pg.mixer.Sound("Sounds/select.wav")
        self.sound_back_button = pg.mixer.Sound("Sounds/deSelect.wav")
        self.sound_flag_placement = pg.mixer.Sound("Sounds/flagPlacement.wav")
        self.sound_boom = pg.mixer.Sound("Sounds/boom.wav")

        # КНОПКИ
        self.button_play = Button((WIDTH - 250) // 2, 300, 250, 80, 
                            "ИГРАТЬ",
                            COLOR_BLACK_FONT,
                            COLOR_PLAY_BUTTON,
                            pg.font.SysFont("Comic Sans MS", 34)
                            )
        self.button_statistics = Button((WIDTH - 200) // 2, 410, 200, 65, 
                            "статистика",
                            COLOR_BLACK_FONT,
                            COLOR_STATISTICS_BUTTON,
                            pg.font.SysFont("Comic Sans MS", 28)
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
                            pg.font.SysFont("Comic Sans MS", 28, True)
                            )
        self.button_restart_game = Button((WIDTH - 200) // 2, 500, 200, 65,
                            "НОВАЯ ИГРА",
                            COLOR_BLACK_FONT,
                            COLOR_RESTART_BUTTON_BG,
                            pg.font.SysFont("Comic Sans MS", 28, True)
                            )
        self.button_switch_difficulty_EASY = Button(785, 315, 300, 50, "Сложность: ЛЕГКАЯ", COLOR_BLACK_FONT, COLOR_OPENED_CELL_EMPTY, pg.font.SysFont("Comic Sans MS", 22, True))
        self.button_switch_difficulty_MEDIUM = Button(785, 315, 300, 50, "Сложность: СРЕДНЯЯ", COLOR_BLACK_FONT, COLOR_OPENED_CELL_EMPTY, pg.font.SysFont("Comic Sans MS", 22, True))
        self.button_switch_difficulty_HARD = Button(785, 315, 300, 50, "Сложность: СЛОЖНАЯ", COLOR_BLACK_FONT, COLOR_OPENED_CELL_EMPTY, pg.font.SysFont("Comic Sans MS", 22, True))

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


        self.new_game(self.cur_diff)

    def new_game(self):
        self.current_board = Board(self.cur_diff[0], self.cur_diff[1], self.cur_diff[3])
        self.current_board_view = BoardDraw(self.current_board, self.cur_diff[2])
        self.game_screen_state = "ongoing"
        self.game_timer.reset()
