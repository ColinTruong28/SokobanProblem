import time
import click
from sokoban import Sokoban
from search import astar_search
from search import ucs_search

# THIS FILE IS FOR SOLVING SOKOBAN PUZZLES
#   _____                            _              _
#  |_   _|                          | |            | |
#    | |  _ __ ___  _ __   ___  _ __| |_ __ _ _ __ | |_
#    | | | '_ ` _ \| '_ \ / _ \| '__| __/ _` | '_ \| __|
#   _| |_| | | | | | |_) | (_) | |  | || (_| | | | | |_
#  |_____|_| |_| |_| .__/ \___/|_|   \__\__,_|_| |_|\__|
#                  | |
#                  |_|
# YOUR NAME: Colin Truong
# YOUR WPI ID: 997075740
# FINISH THE ASSIGNMENT IN `sokoban.py` AND `search.py`
# YOU MAY MODIFY THIS FILE BUT THE COMMAND LINE INTERFACE MUST REMAIN UNCHANGED
# REQUIRED PACKAGES: click


@click.command()
@click.option(
    "--input",
    "input_file",
    required=True,
    type=click.Path(exists=True),
    help="Path to the input file containing the Sokoban level.",
)
@click.option(
    "--output",
    "output_file",
    required=True,
    help="Path to the output file to write the solution.",
)
def main(input_file, output_file):
    board = []
    with open(input_file, "r") as f:
        for l in f:
            if l:
                board.append(l)

    # board is a list of strings containing rows in the input file, you need to parse it into your state representation.
    problem = Sokoban(board)
    count = 1
    if count == 1:
        start_time = time.time()
        result, expanded_nodes = astar_search(problem)
        print("A* Search completed in {:.2f} seconds.".format(time.time() - start_time))
        print("Expanded {} nodes.".format(expanded_nodes))

        if not result:
            print("No solution found.")
            soln = []
        else:
            # Depending on your Sokoban formulation, you may need to convert your solution format to fulfill the output requirement.
            soln = result.solution()
            print("Solution found with {} moves.".format(len(soln)))
        print("".join(soln))
        with open(output_file, "w") as f:
            f.write("".join(soln))
        count += 1
    if count == 2:
        start_time = time.time()
        result, expanded_nodes = ucs_search(problem)
        print("UCS Search completed in {:.2f} seconds.".format(time.time() - start_time))
        print("Expanded {} nodes.".format(expanded_nodes))

        if not result:
            print("No solution found.")
            soln = []
        else:
            # Depending on your Sokoban formulation, you may need to convert your solution format to fulfill the output requirement.
            soln = result.solution()
            print("Solution found with {} moves.".format(len(soln)))
        print("".join(soln))
        with open(output_file, "w") as f:
            f.write("".join(soln))
        count += 1

if __name__ == "__main__":
    main()
