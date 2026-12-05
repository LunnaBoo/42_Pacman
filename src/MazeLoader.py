from src.Cell import Cell


class MazeLoader:
    """Converts the external maze representation into our Cell grid."""

    NORTH = 1
    EAST = 2
    SOUTH = 4
    WEST = 8

    @staticmethod
    def convert(raw_maze: list[list[int]]) -> list[list[Cell]]:
        """Convert the integer matrix into a matrix of Cell objects.

        This method does not generate a maze.
        It only converts an existing maze representation.
        """

        if not raw_maze or not raw_maze[0]:
            raise ValueError("Maze cannot be empty.")

        width = len(raw_maze[0])

        if any(len(row) != width for row in raw_maze):
            raise ValueError("Maze must be rectangular.")

        grid: list[list[Cell]] = []

        for y, row in enumerate(raw_maze):
            cell_row: list[Cell] = []

            for x, walls in enumerate(row):
                if not isinstance(walls, int) or not 0 <= walls <= 15:
                    raise ValueError(
                        f"Invalid wall value at position ({x}, {y}).")

                cell = Cell(
                    pos=(x, y),
                    visited=False,
                    is_42=(walls == 15))

                cell.north = bool(walls & MazeLoader.NORTH)
                cell.east = bool(walls & MazeLoader.EAST)
                cell.south = bool(walls & MazeLoader.SOUTH)
                cell.west = bool(walls & MazeLoader.WEST)

                cell_row.append(cell)

            grid.append(cell_row)

        return grid
