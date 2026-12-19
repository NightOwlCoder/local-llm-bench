class BowlingGame:
    def __init__(self):
        self.rolls = []
        self.frame = 0  # current frame index (0-9)
        self.rolls_in_frame = 0
        self.game_over = False

    def roll(self, pins):
        if self.game_over:
            raise ValueError("Game is over; no more rolls allowed")
        if not isinstance(pins, int) or isinstance(pins, bool):
            raise ValueError("Roll must be an integer")
        if pins < 0 or pins > 10:
            raise ValueError("Roll must be between 0 and 10 pins")

        if self.frame < 9:
            if self.rolls_in_frame == 0:
                self.rolls.append(pins)
                self.rolls_in_frame = 1
                if pins == 10:
                    # Strike ends the frame
                    self._advance_frame()
            else:
                if pins + self.rolls[-1] > 10:
                    raise ValueError(
                        "Two rolls in a frame cannot score more than 10 pins"
                    )
                self.rolls.append(pins)
                self._advance_frame()
        else:
            # Tenth frame: may have up to three rolls
            if self.rolls_in_frame == 0:
                self.rolls.append(pins)
                self.rolls_in_frame = 1
            elif self.rolls_in_frame == 1:
                prev = self.rolls[-1]
                if prev == 10:
                    # First fill ball after a strike: any 0-10 is valid
                    self.rolls.append(pins)
                    self.rolls_in_frame = 2
                else:
                    if prev + pins > 10:
                        raise ValueError(
                            "Two rolls in a frame cannot score more than 10 pins"
                        )
                    self.rolls.append(pins)
                    self.rolls_in_frame = 2
                    if prev + pins < 10:
                        # Open tenth frame: no fill balls
                        self.game_over = True
                    # A spare earns one fill ball; game not over yet
            else:
                # Final fill ball of the tenth frame
                frame_start = self.rolls[18] if len(self.rolls) >= 18 else 0
                first_fill = self.rolls[-1]
                if frame_start == 10 and first_fill != 10 and first_fill + pins > 10:
                    raise ValueError(
                        "Bonus rolls cannot exceed 10 unless the first is a strike"
                    )
                self.rolls.append(pins)
                self.game_over = True

    def _advance_frame(self):
        self.frame += 1
        self.rolls_in_frame = 0

    def score(self):
        if not self.game_over:
            raise ValueError("Game is not complete; cannot score")

        total = 0
        index = 0
        for _frame in range(10):
            if self.rolls[index] == 10 and _frame < 9:
                # Strike
                total += 10 + self.rolls[index + 1] + self.rolls[index + 2]
                index += 1
            elif _frame < 9 and self.rolls[index] + self.rolls[index + 1] == 10:
                # Spare
                total += 10 + self.rolls[index + 2]
                index += 2
            elif _frame < 9:
                # Open frame
                total += self.rolls[index] + self.rolls[index + 1]
                index += 2
            else:
                # Tenth frame: just sum the remaining rolls
                total += sum(self.rolls[index:])
                index = len(self.rolls)
        return total