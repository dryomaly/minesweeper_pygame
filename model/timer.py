class Timer:
    def __init__(self):
        self.is_timer_going = False
        self.timer = 0


    def reset(self):
        self.is_timer_going = False
        self.timer = 0

    def start(self):
        self.is_timer_going = True

    def stop(self):
        self.is_timer_going = False

    def update(self, dt):
        if self.is_timer_going:
            self.timer += dt
        