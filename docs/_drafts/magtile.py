"""Proof-of-concept for magnetic tile definition and model format.

This is intended to be very rough as the idea is to prove if it functional.
"""

import dataclasses
import io
import itertools
import math
import pathlib
import sys
import typing
import unittest

SQUARE_TILE = """ID: 1000
Name: 2x2 Square
Author: Donno
Licence: CC0-1.0

CORNERS
0 0
0 2
2 2
2 0

MAG 2 0 1
MAG 2 1 2
MAG 2 2 3
MAG 2 3 0

QUAD 0 1 2 4
"""

RHS_TRIANGLE_TILE = """ID: 1001
Name: 2x2 Right Angle Triangle
Author: Donno
Licence: CC0-1.0

CORNERS
0 0
0 2
2 2

MAG 2 0 1
MAG 2 1 2
MAG 2 2 0
"""

RECTANGLE_2X6_TILE = """
ID: 1010
Name: 2x6 Square
Author: Donno
Licence: CC0-1.0

CORNERS
0 0
0 2
6 2
6 0

MAG 2 0 1
MAG 4 1 2
MAG 2 2 3
MAG 4 3 0

# This is incomplete, the interior magnets can't be handled.
"""


@dataclasses.dataclass
class MagnetPlacement:
    count: int
    """The number of magnets"""
    start: int
    """The corner that the magnets starts on"""
    end: int
    """The corner that the magnets end on"""


class Tile:
    def __init__(
        self,
        properties: dict[str, str],
        corners: list[tuple[int, int]],
        magnets: list[MagnetPlacement],
    ):
        self.properties = properties
        self.corners = corners
        self.magnets = magnets

    def __getitem__(self, key):
        return self.properties[key]


def read_tile_from_file(path: pathlib.Path):
    """Read the tile given its definition in the file at path."""
    with path.open("r", encoding="utf-8") as reader:
        return read_tile(reader)


def read_tile(content: typing.IO[str]) -> Tile:
    """Read the tile given its definition from content."""
    # keywords = {"MAG", "CORNERS", "QUAD"}
    it = iter(content.readlines())

    # Read the properties,.
    properties = {}
    for line in it:
        line = line.strip()
        if not line:
            # A blank line should separate the properties from the
            # instructions.
            break
        key, _, value = line.partition(": ")
        properties[key] = value

    # Read the instructions.
    state = ""

    corners = []
    magnets: list[MagnetPlacement] = []

    for line in it:
        line = line.strip()
        if not line:
            state = ""  # Reset
            continue

        if line.startswith("#"): continue # Comment

        if state == "CORNERS":
            a, b = line.split(" ")
            corners.append((int(a), int(b)))

        if line == "CORNERS":
            state = "CORNERS"
            continue

        if line == "CORNERS":
            state = "CORNERS"
            continue

        if line.startswith("MAG "):
            operands = line.split(" ")[1:]
            magnets.append(MagnetPlacement(*(int(operand) for operand in operands)))

    return Tile(properties, corners, magnets)


def offset_line(
    p1: tuple[int, int],
    p2: tuple[int, int],
    distance: int,
) -> tuple[int, int]:
    """Offset a line defined by two points by the given distance.

    The other way to word this is create parallel line from the line p1 to p2
    that is offset the  specific distance from that starting distance.
    It uses he line's perpendicular unit normal vector.
    """
    x1, y1 = p1
    x2, y2 = p2

    dx = x2 - x1
    dy = y2 - y1
    length = math.hypot(dx, dy)

    if length == 0:
        raise ValueError("Points cannot be identical.")

    # Perpendicular unit normal vector
    nx = -dy / length
    ny = dx / length

    # Offset endpoints
    p1_new = (x1 + distance * nx, y1 + distance * ny)
    p2_new = (x2 + distance * nx, y2 + distance * ny)

    return p1_new, p2_new


def point_along_line(
    a: tuple[int, int],
    b: tuple[int, int],
    t: float,
) -> tuple[float, float]:
    """x = a_x + t * (b_x - a_x) likewise for y"""
    return (
        a[0] + t * (b[0] - a[0]),
        a[1] + t * (b[1] - a[1]),
    )


def point_along_line_by_distance(
    a: tuple[int, int],
    b: tuple[int, int],
    distance: int,
):
    """Return point along line from a to b given distance from a."""
    length = math.sqrt((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2)
    if distance < 0:
        # Take the distance from the end of the line. backwards.
        t = math.fabs(distance) / length
        return point_along_line(b, a, t)

    t = distance / length
    return point_along_line(a, b, t)


def bounds(tile: Tile) -> list[int, int, int, int]:
    """Return the bounds of the tile.

    Result is left, bottom, width, height
    """
    left = min(x for x, _ in tile.corners)
    right = max(x for x, _ in tile.corners)
    top = max(y for _, y in tile.corners)
    bottom = min(y for _, y in tile.corners)
    return left, bottom, right - left, top - bottom


def to_svg(tile: Tile, show_magnets: bool = True) -> str:
    """Convert the given tile to SVG representation."""
    corner_count = len(tile.corners)
    if corner_count < 3:
        raise ValueError("Too few corners/points")

    # TODO: Add function to get bounds of the diagram and include padding.
    # TODO: Accept a colour for the tile.
    # It would would be to recognise a rectangle and use a <rect> instead of
    # <polygon>.

    scale = 50  # 1 drawing unit = 50px in the SVG.
    margin_x, margin_y = (10, 10)
    magnet_offset_away = 5
    """Offset of the magnets away from the edge.

    This is the distance of the between the magnet and the edge that is
    parallel to the the longest edge of the magnet.
    """
    magnet_end_offsets = 10
    """Offset at ends of the magnets away from the edges.

    This is the distance of the between the shortest edge of the magnets and
    and the edges of the tile.
    """

    min_x, min_y, width, height = [v * scale for v in bounds(tile)]
    scene_width = width + margin_x * 2
    scene_height = height + margin_y * 2
    with io.StringIO() as builder:
        builder.write(f"""<svg xmlns="http://www.w3.org/2000/svg"
  width="{scene_width}" height="{scene_height}"
  viewBox="{min_x} {min_y} {scene_width} {scene_height}"
>
""")
        points = [(margin_x + x * scale, margin_y + y * scale) for x, y in tile.corners]
        builder.write(f"""  <polygon
points="{' '.join(f'{x},{y}' for x, y in points)}"
fill="green"
stroke="black"
stroke-width="2"
/>""")

        def point_to_str(x: int, y: int) -> str:
            return f"{x},{y}"

        if show_magnets:

            def _split_line(start, end, ratio):
                """Split the line given by start and end by given ratio.

                This returns the point either side of the line at ratio.
                """
                split_point = point_along_line(start, end, ratio)

                before_split = point_along_line_by_distance(
                    start, split_point, -magnet_end_offsets / 2
                )

                after_split = point_along_line_by_distance(
                    split_point, end, magnet_end_offsets / 2
                )
                return before_split, after_split

            # This requires calculation the magnet position along the edges.
            for magnet in tile.magnets:
                print(f"<!-- {magnet} -->")
                start_point, end_point = offset_line(
                    points[magnet.start],
                    points[magnet.end],
                    distance=-magnet_offset_away,
                )
                new_start = point_along_line_by_distance(
                    start_point, end_point, magnet_end_offsets
                )
                new_end = point_along_line_by_distance(
                    start_point, end_point, -magnet_end_offsets
                )

                splits = [i / magnet.count for i in range(1, magnet.count)]
                magnet_points = [new_start]
                for split in splits:
                    magnet_points.extend(_split_line(start_point, end_point, split))
                magnet_points.append(new_end)

                second_pair = False
                for s, e in itertools.pairwise(magnet_points):
                    if second_pair:
                        second_pair = False
                        continue
                    second_pair = True
                    builder.write(f"""  <polygon
            points="{' '.join([
                point_to_str(*s),
                point_to_str(*e),
                ])}"
            fill="black"
            stroke="black"
            stroke-width="2"
            />""")
        builder.write("</svg>\n")
        return builder.getvalue()


class TileReaderSquareTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        with io.StringIO(SQUARE_TILE) as content:
            cls.tile = read_tile(content)

    def test_properties(self):
        tile = self.tile
        self.assertEqual(tile["ID"], "1000")
        self.assertEqual(tile["Author"], "Donno")
        self.assertEqual(tile["Licence"], "CC0-1.0")

    def test_corners(self):
        corners = self.tile.corners
        self.assertEqual(len(corners), 4)
        self.assertEqual(corners[0], (0, 0))
        self.assertEqual(corners[1], (0, 2))
        self.assertEqual(corners[2], (2, 2))
        self.assertEqual(corners[3], (2, 0))

    def test_magnets(self):
        magnets = self.tile.magnets
        self.assertEqual(len(magnets), 4)
        self.assertEqual(magnets[0].count, 2)
        self.assertEqual(magnets[1].count, 2)
        self.assertEqual(magnets[2].count, 2)
        self.assertEqual(magnets[3].count, 2)


if __name__ == "__main__":
    if len(sys.argv) == 2:
        tile = read_tile_from_file(pathlib.Path(sys.argv[1]))
        print(tile.properties)
    else:
        with io.StringIO(SQUARE_TILE) as content:
            print(to_svg(read_tile(content)))
