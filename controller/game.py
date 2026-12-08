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

    def update(self, dt):
        if self.screen_state == "game" and self.game_screen_state == "ongoing":
            self.game_timer.update(dt)

    def run(self):
        while self.is_running:
            dt = self.clock.tick(FPS)
            self.handle_events()
            self.update(dt)
            self.draw()
            pg.display.flip()
        pg.quit()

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
        if self.screen_state == "menu":
        
            self.screen.blit(self.bg_image_1, (0, 0))
            self.screen.blit(self.overlay, (0, 0))
            self.screen.blit(self.game_name_image, self.game_name_rect)
    
            self.button_play.draw(self.screen)
            self.button_statistics.draw(self.screen)
            self.button_exit.draw(self.screen)
            if self.cur_diff == BOARD_EASY:
                self.button_switch_difficulty_EASY.draw(self.screen)
            elif self.cur_diff == BOARD_MEDIUM:
                self.button_switch_difficulty_MEDIUM.draw(self.screen)
            elif self.cur_diff == BOARD_HARD:
                self.button_switch_difficulty_HARD.draw(self.screen)

        elif self.screen_state == "game":
            self.screen.fill(COLOR_GAME_BG)
            self.current_board_view.draw(self.screen)
    
            self.button_back_menu.draw(self.screen)
    
            if self.game_screen_state == "lost":
                self.screen.blit(self.overlay, (0, 0))
                self.screen.blit(self.wasted_image, (0, 0))
                self.button_back_menu.draw(self.screen)
                self.button_restart_game.draw(self.screen)
    
            elif self.game_screen_state == "won":
                self.screen.blit(self.overlay, (0, 0))
                self.screen.blit(self.mission_passed_image, self.mission_passed_rect)
                self.button_back_menu.draw(self.screen)
                self.button_restart_game.draw(self.screen)
    
            pg.draw.rect(self.screen, COLOR_TIMER_PLATE, self.timer_plate, border_radius=8)
            
            timer_str = f"Время: {format_time(self.game_timer.timer)}"
            timer_text = self.timer_font.render(timer_str, True, COLOR_BLACK_FONT)
            timer_text_rect = timer_text.get_rect(midleft=(self.timer_plate.left + 15, self.timer_plate.centery))
            self.screen.blit(timer_text, timer_text_rect)

        elif self.screen_state == "statistics":
            self.screen.fill(COLOR_STATISTICS_BG)
            
            y_of_text = self.statistics_plate.top + Y_STEP_FOR_STATS
            stats_list = [
                f"Сыграно игр: {self.game_stats.stats['all_games']}",
                f"Побед: {self.game_stats.stats['wins']}",
                f"Поражений: {self.game_stats.stats['losses']}",
                f"Открыто клеток: {self.game_stats.stats['opened_cells']}",
                "----------------------------------------------------",
                "Лучшее время:",
                f" - Легкая: {format_time(self.game_stats.stats['best_time']['EASY'])} с.",
                f" - Средняя: {format_time(self.game_stats.stats['best_time']['MEDIUM'])} с.",
                f" - Сложная: {format_time(self.game_stats.stats['best_time']['HARD'])} с."
            ]
    
            pg.draw.rect(self.screen, COLOR_STATISTICS_FRONT_PLATE, self.statistics_plate, border_radius=8)
    
            player_name_str = getpass.getuser()
            player_name_text = self.statistics_font.render(player_name_str, True, COLOR_LIGHTYELLOW_FONT)
            player_name_text_rect = player_name_text.get_rect(center=(self.statistics_plate.centerx, self.statistics_plate.top + 25))
            self.screen.blit(player_name_text, player_name_text_rect)
    
            for line in stats_list: 
                stats_text = self.statistics_font.render(line, True, COLOR_WHITE_FONT)
                stats_text_rect = stats_text.get_rect(topleft=(self.statistics_plate.left + 15, y_of_text))
                y_of_text += Y_STEP_FOR_STATS
                self.screen.blit(stats_text, stats_text_rect)
    
            self.button_back_menu.draw(self.screen)
