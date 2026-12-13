import pygame as pg
import getpass
from const import *
from controller.screen_state import ScreenState
from model.states import BoardState


def format_time(time):
    if time is None:
        return "_.___"
    else:
        return f"{time / 1000:.3f}"


class ScreenDraw:
    def __init__(self, screen, game):
        self.screen = screen
        self.game = game
        self.buttons = game.buttons


        self.overlay = pg.Surface((WIDTH, HEIGHT))
        self.overlay.fill(COLOR_DARKENING_BG)
        self.overlay.set_alpha(120)

        self.timer_plate = pg.Rect(0, 0, 260, 60)
        self.timer_plate.bottomleft = (20, HEIGHT - 20)

        self.statistics_plate = pg.Rect(0, 0, 550, 650)
        self.statistics_plate.center = (WIDTH // 2, HEIGHT // 2)

        self.timer_font = pg.font.SysFont(FONT_MAIN, 28)
        self.statistics_font = pg.font.SysFont(FONT_MAIN, 24)
        self.hint_font = pg.font.SysFont(FONT_MAIN, 24)

        self.bg_image_1 = pg.image.load("Images/MENU_BG.png")

        self.game_name_image = pg.image.load("Images/GAME_NAME.png").convert_alpha()
        self.game_name_image = pg.transform.smoothscale(self.game_name_image, (600, 200))
        self.game_name_rect = self.game_name_image.get_rect(midbottom=(WIDTH // 2, self.buttons.play.rect.top - 60))
        self.wasted_image = pg.image.load("Images/WASTED.png").convert_alpha()
        self.wasted_image = pg.transform.scale(self.wasted_image, (WIDTH, HEIGHT))
        self.mission_passed_image = pg.image.load("Images/PASSED(won).png").convert_alpha()
        self.mission_passed_image = pg.transform.scale(self.mission_passed_image, (696, 204))
        self.mission_passed_rect = self.mission_passed_image.get_rect(center=(WIDTH // 2, HEIGHT // 2))

    def draw_menu(self):
        self.screen.blit(self.bg_image_1, (0, 0))
        self.screen.blit(self.overlay, (0, 0))
        self.screen.blit(self.game_name_image, self.game_name_rect)

        self.buttons.play.draw(self.screen)
        self.buttons.statistics.draw(self.screen)
        self.buttons.exit.draw(self.screen)
        if self.game.cur_diff == BOARD_EASY:
            self.buttons.switch_difficulty_EASY.draw(self.screen)
        elif self.game.cur_diff == BOARD_MEDIUM:
            self.buttons.switch_difficulty_MEDIUM.draw(self.screen)
        elif self.game.cur_diff == BOARD_HARD:
            self.buttons.switch_difficulty_HARD.draw(self.screen)

    def draw_game(self):
        self.screen.fill(COLOR_GAME_BG)
        self.game.current_board_view.draw(self.screen)

        self.buttons.back_menu.draw(self.screen)

        self.buttons.hint.draw(self.screen)
        hint_str = f"Подсказка: {self.game.adviser_bot.hints_left}"
        hint_text = self.hint_font.render(hint_str, True, COLOR_BLACK_FONT)
        hint_text_rect = hint_text.get_rect(
            center=(self.buttons.hint.rect.centerx, self.buttons.hint.rect.centery)
        )
        self.screen.blit(hint_text, hint_text_rect)

        if self.game.no_safe_move:
            no_hint_str = "Нет доступных ходов"
            no_hint_text = self.hint_font.render(no_hint_str, True, COLOR_BLACK_FONT)
            no_hint_text_rect = no_hint_text.get_rect(
                midleft=(self.buttons.hint.rect.right + 10, self.buttons.hint.rect.centery)
            )
            self.screen.blit(no_hint_text, no_hint_text_rect)

        if self.game.current_board.status == BoardState.LOST:
            self.screen.blit(self.overlay, (0, 0))
            self.screen.blit(self.wasted_image, (0, 0))
            self.buttons.back_menu.draw(self.screen)
            self.buttons.restart_game.draw(self.screen)

        elif self.game.current_board.status == BoardState.WON:
            self.screen.blit(self.overlay, (0, 0))
            self.screen.blit(self.mission_passed_image, self.mission_passed_rect)
            self.buttons.back_menu.draw(self.screen)
            self.buttons.restart_game.draw(self.screen)

        pg.draw.rect(self.screen, COLOR_TIMER_PLATE, self.timer_plate, border_radius=8)

        timer_str = f"Время: {format_time(self.game.game_timer.timer)}"
        timer_text = self.timer_font.render(timer_str, True, COLOR_BLACK_FONT)
        timer_text_rect = timer_text.get_rect(midleft=(self.timer_plate.left + 15, self.timer_plate.centery))
        self.screen.blit(timer_text, timer_text_rect)

    def draw_stats(self):
        self.screen.fill(COLOR_STATISTICS_BG)

        y_of_text = self.statistics_plate.top + Y_STEP_FOR_STATS
        stats_list = [
            f"Сыграно игр: {self.game.game_stats.stats['all_games']}",
            f"Побед: {self.game.game_stats.stats['wins']}",
            f"Поражений: {self.game.game_stats.stats['losses']}",
            f"Открыто клеток: {self.game.game_stats.stats['opened_cells']}",
            "----------------------------------------------------",
            "Лучшее время:",
            f" - Легкая: {format_time(self.game.game_stats.stats['best_time']['EASY'])} с.",
            f" - Средняя: {format_time(self.game.game_stats.stats['best_time']['MEDIUM'])} с.",
            f" - Сложная: {format_time(self.game.game_stats.stats['best_time']['HARD'])} с."
        ]

        pg.draw.rect(self.screen, COLOR_STATISTICS_FRONT_PLATE, self.statistics_plate, border_radius=8)

        player_name_str = getpass.getuser()
        player_name_text = self.statistics_font.render(player_name_str, True, COLOR_LIGHTYELLOW_FONT)
        player_name_text_rect = player_name_text.get_rect(
            center=(self.statistics_plate.centerx, self.statistics_plate.top + 25))
        self.screen.blit(player_name_text, player_name_text_rect)

        for line in stats_list:
            stats_text = self.statistics_font.render(line, True, COLOR_WHITE_FONT)
            stats_text_rect = stats_text.get_rect(topleft=(self.statistics_plate.left + 15, y_of_text))
            y_of_text += Y_STEP_FOR_STATS
            self.screen.blit(stats_text, stats_text_rect)

        self.buttons.back_menu.draw(self.screen)

    def draw(self):
        if self.game.screen_state == ScreenState.MENU:
            self.draw_menu()

        elif self.game.screen_state == ScreenState.GAME:
            self.draw_game()

        elif self.game.screen_state == ScreenState.STATISTICS:
            self.draw_stats()







