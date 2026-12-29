"""More tools for the driving pictures: a canvas with the see-through colour
at index 255, and pictures typed as rows of characters."""
from PIL import Image

from pencil import Canvas

CLEAR = "clear"
CLEAR_INDEX = 255


class DriveCanvas(Canvas):
    def __init__(self, palette, w=256, h=192, ground=None):
        super().__init__(palette, w, h)
        self.index[CLEAR] = CLEAR_INDEX
        self.levels[CLEAR_INDEX] = (7, 0, 7)
        if ground:
            self.px[:] = self.index[ground]

    def stamp(self, x, y, rows, key):
        """Puts typed pixels down. key maps a character to a colour; a
        character that is not in it leaves the picture as it is."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in key:
                    self.dot(x + i, y + j, key[ch])

    def rows(self, col, *runs):
        """Flat strokes: (y, x0, x1), both ends included."""
        for y, x0, x1 in runs:
            for x in range(int(x0), int(x1) + 1):
                self.dot(x, y, col)

    def of(self, *cols):
        """The pixels that have one of these colours now."""
        out = self.px == self.index[cols[0]]
        for n in cols[1:]:
            out |= self.px == self.index[n]
        return out


def enlarge(im, times=4):
    return im.resize((im.width * times, im.height * times), Image.NEAREST)
