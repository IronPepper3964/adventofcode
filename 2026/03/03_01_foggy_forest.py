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
## Loop through each cell.  
## When you find a `#`, start searching for another `#` in the same row.  
##  If you find another, note the distance betweent them.  Then check the same distance down from both the starting cell and this cell.  If both are a `#`, then this is a square.
## Continue checking for more `#`s on the same row until you reach the end, so you know if you found them all.
##
## There are likely chances to quit early - but not a goal for v1
###############

def get_loc_symbol(x:int, y:int) -> str:
    logger.debug(puzzle_input[x][y])
    return puzzle_input[x][y]

def is_tree(x:int, y:int) -> bool:
    return get_loc_symbol(x, y) == '#'

def check_is_square(start_x:int, start_y:int, distance:int) -> bool:
    #Check if you are out of bounds anywhere - if so, return False as it is not possible to be a square.
    boundry = len(puzzle_input)
    if start_x+distance >= boundry or start_y+distance >= boundry:
        logger.debug("Square cannot be in bounds")
        return False

    if is_tree(start_x, start_y) and is_tree(start_x, start_y+distance) and is_tree(start_x+distance, start_y) and is_tree(start_x+distance, start_y+distance):
        return True
    return False

test_coord = (0,0)
logger.debug(is_tree(*test_coord))

logger.debug(check_is_square(*test_coord, 4))

squares:int = 0

for ir, r in enumerate(puzzle_input):
    for ic, c in enumerate(r):
        logger.debug(f"({ir},{ic}) | {c}")
        if c == '#':
            logger.debug("Checking for squares:")
            for icheck, check in enumerate(r[ic+1:]):
                logger.debug(check)
                if check == '#':
                    logger.debug(f"Tree check: ({ir},{(icheck+ic+1)}) | distace to check: {icheck+1}")
                    if check_is_square(ir, ic, icheck+1):
                        squares += 1
            logger.debug("End Checking for squares")

logger.info(f"Answer: {squares}")