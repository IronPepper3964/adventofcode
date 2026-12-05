# https://adventofcode.com/2026/day/1
#
# Rules:
# identify the three lease common IDs in the list
# multiply together the three IDs which appear most often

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
    with open("2026/01/input/aoc01_example.txt", "r") as file:
        puzzle_input = file.readlines()
else:
    with open("2026/01/input/aoc01_01.txt", "r") as file:
        puzzle_input = file.readlines()

def clean_input_lines(in_puzzle_input) -> List[str]:
    cleaned_input: List[str] = []
    for i in in_puzzle_input:
        cleaned_input.append(i.strip())
    return cleaned_input

puzzle_input = clean_input_lines(puzzle_input)

logger.debug(puzzle_input)

######
## End Generic AoC setup
######

def get_id_count_in_puzzle_input(in_id:int) -> int:
    count = 0
    for pi in puzzle_input:
        if in_id == int(pi):
            count = count + 1
    return count

ids = []

# Deduplicate the list
for cur_id in puzzle_input:
    if cur_id not in ids:
        ids.append(cur_id)

most_common_ids = []
top_id_count:int = 3

for i in ids:
    tmp_most_common_ids = []
    logger.debug(f"{i} : {get_id_count_in_puzzle_input(int(i))}")
    curr_count = get_id_count_in_puzzle_input(int(i))
    added:bool = False
    for mci in most_common_ids:
        if not added and curr_count > get_id_count_in_puzzle_input(int(mci)):
            tmp_most_common_ids.append(i)
            added = True
        tmp_most_common_ids.append(mci)
    # Did you ever add the current id?
    if not added:
        tmp_most_common_ids.append(i)

    #Overwrite the original list
    most_common_ids = tmp_most_common_ids

logger.debug(most_common_ids)
logger.debug(most_common_ids[3:])

# Multiply together to get the answer:
id_count = len(most_common_ids)
logger.info(f"Answer: {int(most_common_ids[id_count-1]) * int(most_common_ids[id_count-2]) * int(most_common_ids[id_count-3])}")
