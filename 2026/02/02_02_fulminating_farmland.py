import logging
from typing import List, Tuple

######
## Generic AoC setup
######

log_level = logging.INFO
logging.basicConfig(level=log_level, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

use_example_input: bool = False

if use_example_input:
    with open("2026/02/input/aoc02_example.txt", "r") as file:
        puzzle_input = file.readlines()
else:
    with open("2026/02/input/aoc02.txt", "r") as file:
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
## The waypoints appear in a repeating pattern of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v). The robot starts at a red waypoint. So, the first few waypoints look like this:
## 
## roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...
## 
## The robot has a program (your puzzle input) which tells it which color of waypoint to go to next. The robot always goes to the very next waypoint of the indicated color.
##
## Starting at a red waypoint, what distance would the program cause the robot to travel?
###############

###############
## Strategy:
##
###############
puzzle_input = puzzle_input[0]
BASE_PROGRAM = 'roygbv'

def get_distance(start_index, target_node) -> Tuple[int, int]:
    # Always start by moving at least one space.
    moves:int = 1
    index = start_index + 1 

    if index > len(BASE_PROGRAM)-1:
        index = 0

    while not BASE_PROGRAM[index] == target_node:
        moves = moves+1
        index = index+1
        if index > len(BASE_PROGRAM)-1:
            index = 0

    return (moves, index)

def rearrange_for_max_distance(in_instructions:str) -> str:
    new_instructions = ""
    base_program_max_distance = str(BASE_PROGRAM[0]) + ''.join(reversed(BASE_PROGRAM[1:]))
    for i in base_program_max_distance:
        for x in in_instructions:
            if x == i:
                new_instructions = new_instructions + x
    return new_instructions


cur_index:int = 0
total_moves:int = 0

max_distance_instructions:str = rearrange_for_max_distance(puzzle_input)

for i in max_distance_instructions:
    logger.debug(i)
    (tmp_moves, cur_index) = get_distance(cur_index, target_node=i)
    total_moves = total_moves + tmp_moves
    logger.debug(f"tmp_moves: {tmp_moves} | cur_index: {cur_index}")

logger.info(f"Answer: {total_moves}")