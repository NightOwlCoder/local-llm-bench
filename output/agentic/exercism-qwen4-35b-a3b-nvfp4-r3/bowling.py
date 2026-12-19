class BowlingGame:
    """Track and score a game of ten-pin bowling."""

    def __init__(self):
        self.frames = []  # list of frames; each frame is a list of rolls

    # -- frame helpers ----------------------------------------------------

    def _current_frame(self):
        """Return the index of the frame currently being rolled, or None."""
        if not self.frames:
            return None
        if self._frame_complete(self.frames[-1], len(self.frames) == 10):
            return None
        return len(self.frames) - 1

    @staticmethod
    def _frame_complete(frame, is_last):
        if not is_last:
            return len(frame) == 2 or (len(frame) == 1 and frame[0] == 10)
        # Tenth frame
        if len(frame) == 0:
            return False
        if frame[0] == 10:
            # strike: needs two fill balls
            return len(frame) == 3
        if len(frame) == 1:
            return False
        if frame[0] + frame[1] == 10:
            # spare: needs one fill ball
            return len(frame) == 3
        # open frame
        return len(frame) == 2

    def _game_complete(self):
        return len(self.frames) == 10 and self._frame_complete(
            self.frames[-1], True
        )

    # -- public API --------------------------------------------------------

    def roll(self, pins):
        if not isinstance(pins, int) or isinstance(pins, bool):
            raise ValueError("pins must be an integer")
        if pins < 0 or pins > 10:
            raise ValueError("pins must be between 0 and 10")
        if self._game_complete():
            raise ValueError("the game is already complete")

        idx = self._current_frame()
        if idx is None:
            if len(self.frames) == 10:
                raise ValueError("cannot roll: all ten frames are done")
            self.frames.append([])
            idx = len(self.frames) - 1

        frame = self.frames[idx]

        if idx == 9:
            # Tenth frame
            if len(frame) == 0:
                frame.append(pins)
            elif len(frame) == 1:
                if frame[0] != 10 and frame[0] + pins > 10:
                    raise ValueError(
                        "two rolls in a frame cannot exceed 10 pins"
                    )
                frame.append(pins)
            elif frame[0] == 10:
                # Fill balls after a strike: if the first fill ball was not
                # a strike, the second cannot exceed 10 pins.
                if frame[1] != 10 and frame[1] + pins > 10:
                    raise ValueError(
                        "bonus rolls after a strike cannot exceed 10 pins"
                    )
                frame.append(pins)
            else:
                # Fill ball after a spare can be any legal roll.
                frame.append(pins)
        else:
            # Frames 1-9
            if len(frame) == 0:
                frame.append(pins)
            else:
                if frame[0] + pins > 10:
                    raise ValueError(
                        "two rolls in a frame cannot exceed 10 pins"
                    )
                frame.append(pins)

    def score(self):
        if len(self.frames) < 10 or not self._game_complete():
            raise ValueError("the game is not complete")

        rolls = [pins for frame in self.frames for pins in frame]
        total = 0
        i = 0
        for _ in range(10):
            if rolls[i] == 10:
                # Strike: 10 plus the next two rolls
                total += 10 + rolls[i + 1] + rolls[i + 2]
                i += 1
            elif rolls[i] + rolls[i + 1] == 10:
                # Spare: 10 plus the next roll
                total += 10 + rolls[i + 2]
                i += 2
            else:
                total += rolls[i] + rolls[i + 1]
                i += 2
        return total