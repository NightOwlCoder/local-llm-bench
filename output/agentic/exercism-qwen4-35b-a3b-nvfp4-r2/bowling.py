class BowlingGame:
    """Keeps track of the score of a game of bowling."""

    def __init__(self):
        # Each element is the list of rolls in one frame. The last element
        # is the frame currently in progress. The tenth frame may hold up
        # to three rolls (fill balls after a strike or spare).
        self._frames = [[]]

    def _is_frame_complete(self, frame):
        """Return True if the given frame has all of its required rolls."""
        is_tenth = len(self._frames) == 10
        if is_tenth:
            if not frame:
                return False
            if frame[0] == 10:
                # Strike in the tenth frame: two fill balls required.
                return len(frame) == 3
            if len(frame) >= 2 and frame[0] + frame[1] == 10:
                # Spare: one fill ball required.
                return len(frame) == 3
            return len(frame) == 2
        # Frames one through nine.
        if len(frame) == 1:
            return frame[0] == 10
        return len(frame) == 2

    def _is_game_complete(self):
        return len(self._frames) == 10 and self._is_frame_complete(self._frames[9])

    def roll(self, pins):
        if not 0 <= pins <= 10:
            raise ValueError("A roll must knock down between 0 and 10 pins")

        if self._is_game_complete():
            raise ValueError("The game is already over; cannot roll again")

        frame = self._frames[-1]
        is_tenth = len(self._frames) == 10

        if frame:
            if len(frame) == 1 and frame[0] != 10:
                # Second roll of a frame: together they cannot exceed 10.
                if sum(frame) + pins > 10:
                    raise ValueError(
                        "The rolls in a frame cannot exceed 10 pins"
                    )
            elif (
                is_tenth
                and len(frame) == 2
                and frame[0] == 10
                and frame[1] != 10
            ):
                # Second fill ball after a strike and a non-strike fill:
                # the two fill balls together cannot exceed 10.
                if frame[1] + pins > 10:
                    raise ValueError(
                        "The fill balls in a frame cannot exceed 10 pins"
                    )

        frame.append(pins)

        if len(self._frames) < 10 and self._is_frame_complete(frame):
            self._frames.append([])

    def score(self):
        if not self._is_game_complete():
            raise ValueError("The game is not complete yet; cannot score it")

        rolls = [roll for frame in self._frames for roll in frame]
        total = 0
        index = 0
        for _ in range(10):
            if rolls[index] == 10:
                # Strike: 10 plus the next two rolls.
                total += 10 + rolls[index + 1] + rolls[index + 2]
                index += 1
            elif rolls[index] + rolls[index + 1] == 10:
                # Spare: 10 plus the next roll.
                total += 10 + rolls[index + 2]
                index += 2
            else:
                total += rolls[index] + rolls[index + 1]
                index += 2
        return total