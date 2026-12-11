COMPARE_FRAMES = 2  # how long a comparison stays highlighted
SWAP_FRAMES = 10  # how long a swap stays highlighted


class Animator:
    """Plays a steps() generator one frame at a time.

    Call update() once per frame. The Visualizer draws what compare and swap
    hold: the indices being compared, and the indices that were just swapped.
    done becomes True after the last step. comparisons, swaps and writes
    count the steps played so far.
    """

    def __init__(self, arr, steps, speed=1.0):
        self.arr = arr  # the list that steps changes in place
        self.steps = steps
        self.speed = speed  # 2.0 plays twice as fast
        self.compare = ()
        self.swap = ()
        self.done = False
        self.comparisons = 0
        self.swaps = 0
        self.writes = 0
        self._kind = None  # the step being shown
        self._indices = ()
        self._length = 0  # how many frames that step lasts
        self._elapsed = 0.0

    def update(self):
        if self.done:
            return

        if self._kind is None or self._elapsed >= self._length:
            try:
                self._kind, self._indices = next(self.steps)
            except StopIteration:
                self.done = True
                self.compare = ()
                self.swap = ()
                return
            if self._kind == "swap":
                self.swaps += 1
            elif self._kind == "write":
                self.writes += 1
            elif self._kind == "compare":
                self.comparisons += 1

            if self._kind in ("swap", "write"):
                self._length = SWAP_FRAMES
            else:
                self._length = COMPARE_FRAMES
            self._elapsed = 0.0

        self._elapsed += self.speed
        self.compare = self._indices if self._kind == "compare" else ()
        self.swap = (
            self._indices
            if self._kind in ("swap", "write")
            else ()
        )
