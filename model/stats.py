import json
import os
from const import BOARD_EASY, BOARD_MEDIUM, BOARD_HARD


class Stats:
    def __init__(self):
        self.stats = None
        self.stats_file_name = "stats.json"
        self.load()


    def reset(self):
        self.stats = {
                "all_games": 0,
                "wins": 0,
                "losses": 0,
                "opened_cells": 0,
                "best_time": {"EASY": None, "MEDIUM": None, "HARD": None}}

    def save(self):
        with open(self.stats_file_name, "w") as f:
            json.dump(self.stats, f)

    def load(self):
        if os.path.exists(self.stats_file_name):
            with open(self.stats_file_name, "r") as f:
                self.stats = json.load(f)
        else:
            self.reset()

    def update_stats(self, game_result, count_opened, difficulty, timer):
        self.stats["all_games"] += 1
        self.stats["opened_cells"] += count_opened

        if game_result == "lost":
            self.stats["losses"] += 1
        elif game_result == "won":
            self.stats["wins"] += 1

            if difficulty == BOARD_EASY:
                diff_name = "EASY"
            elif difficulty == BOARD_MEDIUM:
                diff_name = "MEDIUM"
            else:
                diff_name = "HARD"

            best = self.stats["best_time"][diff_name]
            if best is None or timer < best:
                self.stats["best_time"][diff_name] = timer
        self.save()


