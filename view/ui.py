import pygame as pg
from const import *

class Button:
    def __init__(self, x, y, w, h, 
                text, 
                text_color,
                color, 
                font,
                radius=8,
                sound=None
              ):
        self.rect = pg.Rect(x, y, w, h)
        self.text_color = text_color
        self.color = color
        self.font = font
        self.text = font.render(text, True, text_color)
        self.text_rect = self.text.get_rect(center=self.rect.center)
        self.radius = radius
        self.sound = sound

    def draw(self, screen):
        pg.draw.rect(screen, self.color, self.rect, border_radius=self.radius)
        screen.blit(self.text, self.text_rect)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

    def click(self, pos):
        if self.is_clicked(pos):
            if self.sound is not None:
                self.sound.play()
            return True
        else:
            return False


class Buttons:
    def __init__(self):
        self.sound_main_button = pg.mixer.Sound("Sounds/select.wav")
        self.sound_main_button.set_volume(BUTTON_SOUND_VOLUME)
        self.sound_back_button = pg.mixer.Sound("Sounds/deSelect.wav")
        self.sound_back_button.set_volume(BUTTON_SOUND_VOLUME)
        
        self.play = Button((WIDTH - 250) // 2, 300, 250, 80, 
                            "ИГРАТЬ",
                            COLOR_BLACK_FONT,
                            COLOR_PLAY_BUTTON,
                            pg.font.SysFont(FONT_MAIN, 34),
                            sound=self.sound_main_button
                        )
        self.statistics = Button((WIDTH - 200) // 2, 410, 200, 65, 
                            "статистика",
                            COLOR_BLACK_FONT,
                            COLOR_STATISTICS_BUTTON,
                            pg.font.SysFont(FONT_MAIN, 28),
                            sound=self.sound_main_button
                        )
        self.exit = Button((WIDTH - 160) // 2, 600, 160, 40, 
                            "ВЫХОД",
                            COLOR_BLACK_FONT,
                            COLOR_EXIT_BUTTON,
                            pg.font.SysFont(FONT_MAIN, 18)
                        )
        self.back_menu = Button(20, 20, 140, 60,
                            "< Меню",
                            COLOR_BLACK_FONT,
                            COLOR_BACK_BUTTON,
                            pg.font.SysFont(FONT_MAIN, 28, True),
                            sound=self.sound_back_button
                        )
        self.restart_game = Button((WIDTH - 200) // 2, 500, 200, 65,
                            "НОВАЯ ИГРА",
                            COLOR_BLACK_FONT,
                            COLOR_RESTART_BUTTON_BG,
                            pg.font.SysFont(FONT_MAIN, 28, True),
                            sound=self.sound_main_button
                        )
        self.switch_difficulty_EASY = Button(785, 315, 300, 50,
                            "Сложность: ЛЕГКАЯ",
                            COLOR_BLACK_FONT,
                            COLOR_OPENED_CELL_EMPTY,
                            pg.font.SysFont(FONT_MAIN, 22, True),
                            sound=self.sound_main_button
                        )
        self.switch_difficulty_MEDIUM = Button(785, 315, 300, 50,
                            "Сложность: СРЕДНЯЯ",
                            COLOR_BLACK_FONT,
                            COLOR_OPENED_CELL_EMPTY,
                            pg.font.SysFont(FONT_MAIN, 22, True),
                            sound=self.sound_main_button
                        )
        self.switch_difficulty_HARD = Button(785, 315, 300, 50,
                            "Сложность: СЛОЖНАЯ",
                            COLOR_BLACK_FONT,
                            COLOR_OPENED_CELL_EMPTY,
                            pg.font.SysFont(FONT_MAIN, 22, True),
                            sound=self.sound_main_button
                        )
        self.hint = Button(300, 640, 190, 60,
                            "",
                            COLOR_BLACK_FONT,
                            COLOR_HINT_BUTTON,
                            pg.font.SysFont(FONT_MAIN, 22, True),
                            sound=self.sound_main_button
                        )