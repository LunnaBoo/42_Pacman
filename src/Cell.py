class Cell:
    """
    Represents a cell in the grid-based maze.

    Attributes
    ----------
    pos: tuple[int, int]
        Position (x, y) of the cell in the grid.

    visited: bool
        True if the cell has been visited.

    north, east, south, west: bool
        Flags indicating the presence of walls in each direction.
    """
    def __init__(self, pos: tuple[int, int], visited: bool,
                 is_42: bool = False):
        self.pos: tuple[int, int] = pos
        self.visited: bool = visited
        self.is_42: bool = is_42
        self.north: bool = True
        self.east: bool = True
        self.south: bool = True
        self.west: bool = True

    @staticmethod
    def remove_wall_between(current: "Cell", neighbour: "Cell") -> None:
        """ Remove wall between two cells.

        Parameters
        ---------
        current : "Cell"
            Current cell.
        neighbour : "Cell"
            Neighbour cell of the current cell.

        Remove the walls between current and neighbour cell.
        """
        cx, cy = current.pos
        nx, ny = neighbour.pos

        if nx > cx:
            current.east = False
            neighbour.west = False
        elif nx < cx:
            current.west = False
            neighbour.east = False
        elif ny > cy:
            current.south = False
            neighbour.north = False
        elif ny < cy:
            current.north = False
            neighbour.south = False

    def has_wall(self, direction: str) -> None | bool:
        """ Check if has wall in some direction.

            Parameters
            ---------
            direction : str
                direction to be checked.

            Returns
            -------
                True if have wall at the direction received.
                False if not
        """
        if direction == "N":
            return self.north
        elif direction == "E":
            return self.east
        elif direction == "S":
            return self.south
        elif direction == "W":
            return self.west

        return None

    @staticmethod
    def has_wall_between(cell_a: "Cell", cell_b: "Cell") -> bool:
        """ Check if has wall between two cells.

        Parameters
        ---------
        cell_a : "Cell"
            cell_a, neighbour cell_b
        cell_b : "Cell"
            cell_b, neighbour cell_a
        """
        ax, ay = cell_a.pos
        bx, by = cell_b.pos

        if bx > ax:
            return cell_a.east and cell_b.west
        if bx < ax:
            return cell_a.west and cell_b.east
        if by > ay:
            return cell_a.south and cell_b.north
        if by < ay:
            return cell_a.north and cell_b.south

        return False

    @staticmethod
    def add_wall_between(current: "Cell", neighbour: "Cell") -> None:
        """ Add wall between two cells.

        Parameters
        ---------
        current : "Cell"
            Current cell.
        neighbour : "Cell"
            Neighbour cell of the current cell.

        Add the walls between current and neighbour cell.
        """
        cx, cy = current.pos
        nx, ny = neighbour.pos

        if nx > cx:
            current.east = True
            neighbour.west = True
        elif nx < cx:
            current.west = True
            neighbour.east = True
        elif ny > cy:
            current.south = True
            neighbour.north = True
        elif ny < cy:
            current.north = True
            neighbour.south = True
