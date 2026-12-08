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
    with open("2026/04/input/aoc04_example.txt", "r") as file:
        puzzle_input = file.readlines()
else:
    with open("2026/04/input/aoc04.txt", "r") as file:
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
## [Long description: https://adventofcode.com/2026/day/4]
###############

LABEL_OPTIONS:str = 'roygbv'

def replace_wildcards(in_str:str) -> str:
    # get the first instance of a non-wildcard
    replace_char = ''
    for c in in_str:
        if c != '?':
            replace_char = c
            break

    logger.debug(f'replace wildcards wtih {replace_char}')

    return_str = in_str.replace('?', replace_char)
    logger.debug(f'Updated: {return_str}')

    return return_str

def does_pattern_repeat(in_str, pattern_len) -> bool:
    chunks = get_chunks(in_str, pattern_len)

    for i, chunk in enumerate(chunks):
        chunks[i] = replace_wildcards(chunks[i])

    for i, chunk in enumerate(chunks):
        for c in chunk:
            if not c == chunk[0]:
                return False

    return True

def get_chunks(in_str, pattern_len) -> List [str]:
    logger.debug(f'get_chunks({in_str},{pattern_len})')
    all_chunks = []

    for i in range(0,pattern_len):
        tmp_chunk = ""
        x = 0
        while (x * pattern_len)+i< len(in_str):
            ix = x * pattern_len + i
            tmp_chunk = tmp_chunk + in_str[ix]
            logger.debug(f"char{ix}: {in_str[ix]}")
            x += 1
        all_chunks.append(tmp_chunk)

    logger.debug(f"all_chunks: {all_chunks}")
    return all_chunks

operations:int = 0

for puzzle_line in puzzle_input:
    logger.debug(f'--{puzzle_line}-----------------------------------')
    for i, c in enumerate(puzzle_line):
        if does_pattern_repeat(puzzle_line,i+1):
            operations += i+1
            logger.debug(f"current opperations: {i+1} | total operations: {operations}")
            break

logger.info(f"Answer: {operations}")