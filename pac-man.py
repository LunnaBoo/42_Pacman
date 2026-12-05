import sys
from src.MazeLoader import MazeLoader
from src.Visualization import Visualization

if __name__ == "__main__":
    argv = sys.argv
    argc = len(sys.argv)
    if argc == 2:
        try:
            from mazegenerator import MazeGenerator
            generator = MazeGenerator(size=(20, 20),
                                      perfect=False,
                                      seed=42)
            raw_maze = generator.maze
            grid = MazeLoader.convert(raw_maze)
        except ImportError as error:
            print(f"Error: mazegenerator module is missing.")
            sys.exit(1)
        try:
            from src.ConfigParser import ConfigParser
            config = ConfigParser.from_file(argv[1])
        except ValueError as error:
            print(f"Error: {error}", file=sys.stderr)
            sys.exit(1)
    else:
        print("\nError: Expected exactly one configuration file."
              "\nUsage: python3 pac-man.py config.json")
