import logging
from typing import List

######
## Generic AoC setup
######

log_level = logging.INFO
logging.basicConfig(level=log_level, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

use_example_input: bool = False

if use_example_input:
    with open("2026/03/input/aoc03_example.txt", "r") as file:
        puzzle_input = file.readlines()
else:
    with open("2026/03/input/aoc03.txt", "r") as file:
        puzzle_input = file.readlines()


def clean_input_lines(in_puzzle_input) -> List[str]:
    cleaned_input: List[str] = []
    for i in in_puzzle_input:
        cleaned_input.append(i.strip())
    return cleaned_input


puzzle_input = clean_input_lines(puzzle_input)

logger.debug(puzzle_input)

###############
## Problem:
##
## The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.
###############

###############
## Strategy:
##
## Find all #'s store their coordinates in a list.
## Itterate through the list:
##  Get the x,y offset of each # after the one being tested.
##  Check every other # after this pair to see if it has a matching #.  If so, this is a square.
##  Continue itterating to check all potential matches
###############

###############
## Known Efficiency Issue:
##
## The logic will find each square twice.  Instead of adding logic to not find the second sqaure, I divided the result by 2.
###############

def get_loc_symbol(x:int, y:int) -> str:
    if x < 0 or x >= len(puzzle_input) or y < 0 or y >= len(puzzle_input):
        return ''
    logger.debug(puzzle_input[y][x])
    return puzzle_input[y][x]

def is_tree(x:int, y:int) -> bool:
    return get_loc_symbol(x, y) == '#'

def check_is_square(start_x:int, start_y:int, x_offset:int, y_offset:int) -> bool:
    # Get all of the corners
    if x_offset > 0:
        c1 = (start_x, start_y)
        c2 = (start_x+x_offset, start_y+y_offset)
        c3 = ((start_x-y_offset), (start_y+x_offset))
        c4 = ((start_x-y_offset)+x_offset, (start_y+x_offset)+y_offset)
    else:
        c1 = (start_x, start_y)
        c2 = (start_x+x_offset, start_y+y_offset)
        c3 = ((start_x+y_offset), (start_y-x_offset))
        c4 = (c3[0]+x_offset, c3[1]+y_offset)

    # Are all corners trees?
    if not (is_tree(*c1) and is_tree(*c2) \
        and is_tree(*c3) and is_tree(*c4)):
        return False

    return True


squares:int = 0

for ir, r in enumerate(puzzle_input):
    for ic, c in enumerate(r):
        logger.debug(f"({ir},{ic}) | {c}")
        if c == '#':
            origin = (ic, ir)
            logger.debug("Checking for squares:")
            origin_found: bool = False
            for ic_y, y in enumerate(puzzle_input[ir:]):
                for ic_x, x in enumerate(y):
                    # Don't check anything until you first find the starting point.
                    if not origin_found:
                        if ic_x == origin[0]:
                            origin_found = True
                        continue
                    logger.debug(x)
                    if x == '#':
                        logger.debug(f"Tree check: ({origin[0]},{origin[1]}) | distace to check: ({ic_x-origin[0]},{ic_y})")
                        if check_is_square(origin[0],origin[1],ic_x-origin[0],ic_y ):
                            squares += 1
            logger.debug("End Checking for squares")

logger.info(f"Answer: {squares/2}")