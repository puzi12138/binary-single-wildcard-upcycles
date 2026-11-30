#!/usr/bin/env python3
"""Reproduce the binary single-wildcard upcycles and verify every cyclic window."""

from __future__ import annotations

from argparse import ArgumentParser
from collections.abc import Iterator
from hashlib import sha256
from pathlib import Path


# The seed is Example 8.5, and the blocks are from Theorem 3.1, of D. Fillmore,
# B. Goeckner, R. Kirsch, K. Martin and D. McGinnis, "The existence and
# structure of universal partial cycles", Designs, Codes and Cryptography
# 94, 152 (2026), https://doi.org/10.1007/s10623-026-01841-x.
# The article is licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
# The examples are transcribed with "*" for the wildcard and stored in blocks.
BASE = "001*110*"
PAPER_BLOCKS = (
    """0000010 1111101 0010010 1101101 1110000 0001111 1110011 0101100
       1110010 0101001 1000110 0100001 1011110 0101101 0000110 1101001""",
    """0000001 1111110 0111001 1110110 0100001 1011110 0010001 1101110
       0101001 1100100 0011011 1100110 0110100 1001010 0110000 1001110""",
    """0000001 1101110 1111001 0101110 0010101 1101010 0010001 0001110
       1011001 0000110 1110001 0100111 1011000 0100110 1010001 1111110""",
    """0000001 0111110 1010001 0100110 1011001 0101110 0010101 1101010
       0010001 1001110 0110001 1101110 1000011 0111100 1000001 1111110""",
    """0100001 1011110 0101101 1110011 0101100 1110010 0101001 1000110
       0100000 1011101 0010010 1111101 0110000 0001111 1110000 1001101""",
    """0000001 0111101 1010010 1101101 0010110 1100001 1010110 0100001
       0010010 0111001 1000110 0111100 1010011 0111110 1000001 1111110""",
    """1011010 1110011 0100000 0011111 0100100 1011011 0101100 1110111
       0101000 1110001 0001010 1100000 1011111 1100001 0011010 0100101""",
)


def cyclic_windows(cycle: str, order: int) -> Iterator[str]:
    extended = cycle + cycle[: order - 1]
    for start in range(len(cycle)):
        yield extended[start : start + order]


def verify_cycle(cycle: str, order: int) -> dict[str, int]:
    """Check both completions independently of how the cycle was constructed."""
    if not 1 <= order <= len(cycle) or len(cycle) != 2 ** (order - 1):
        raise ValueError(f"Invalid cycle length for order {order}")
    if set(cycle) - {"0", "1", "*"}:
        raise ValueError("Invalid cycle alphabet")

    start_for_word = {}
    for start, window in enumerate(cyclic_windows(cycle, order)):
        if window.count("*") != 1:
            raise ValueError(f"Expected one wildcard at start {start}")
        for letter in "01":
            word = window.replace("*", letter)
            if word in start_for_word:
                previous_start = start_for_word[word]
                raise ValueError(f"Repeated word {word} at starts {previous_start} and {start}")
            start_for_word[word] = start
    if len(start_for_word) != 2**order:
        raise ValueError("Some binary words are missing")
    return start_for_word


def rotate_word(word: str, start: int) -> str:
    start %= len(word)
    return word[start:] + word[:start]


def double_cycle(cycle: str, order: int) -> str:
    """Apply the doubling theorem to a valid binary cycle of order at least 2."""
    length = len(cycle)
    half = length // 2
    lift = cycle.replace("*", "0") + cycle.replace("*", "1")
    zero_start = (lift + lift[: order - 1]).index("0" * order)
    aligned_cycle = rotate_word(cycle, zero_start)
    punctured_lift = rotate_word(lift, zero_start)[1:]
    auxiliary = "0" * half + punctured_lift * half
    return "".join(
        left + right
        for left, right in zip(aligned_cycle * length, auxiliary, strict=True)
    )


def verify_residues(doubled: str, order: int) -> None:
    """Check the residues directly in the two tracks of the doubled cycle."""
    length = 2 ** (order - 1)
    partial_track = doubled[::2]
    base = partial_track[:length]
    if partial_track != base * length:
        raise ValueError("The partial track has the wrong repetition")
    start_for_word = verify_cycle(base, order)
    residues = set()
    for start, word in enumerate(cyclic_windows(doubled[1::2], order)):
        residue = (start - start_for_word[word]) % length
        if residue >= length // 2 or (word, residue) in residues:
            raise ValueError(f"Invalid auxiliary residue for {word} at start {start}")
        residues.add((word, residue))
    if len(residues) != length**2:
        raise ValueError("Some auxiliary residues are missing")


def print_check(label: str, cycle: str, order: int) -> None:
    words = verify_cycle(cycle, order)
    print(
        f"{label} | {order} | {len(cycle):,} | {cycle.count('*'):,} | {len(words):,}"
    )


def check_doubling(label: str, cycle: str, order: int) -> str:
    doubled = double_cycle(cycle, order)
    verify_residues(doubled, order)
    print_check(label, doubled, 2 * order)
    return doubled


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write-n16",
        type=Path,
        metavar="FILE",
        help="save the order-16 cycle from the order-4 seed as ASCII without a newline",
    )
    args = parser.parse_args()

    print("Example | Order | Windows | Wildcards | Distinct words")
    print_check("Order-4 seed", BASE, 4)
    order_eight = check_doubling("Doubling of the seed", BASE, 4)
    order_sixteen = check_doubling("Second doubling of the seed", order_eight, 8)
    for number, blocks in enumerate(PAPER_BLOCKS, 1):
        order_eight = "*".join(blocks.split()) + "*"
        print_check(f"Theorem 3.1 example {number}", order_eight, 8)
        check_doubling(f"Doubling of example {number}", order_eight, 8)

    output = order_sixteen.encode("ascii")
    if args.write_n16 is not None:
        args.write_n16.write_bytes(output)
    print(f"Recursive order-16 SHA-256 {sha256(output).hexdigest()}")


if __name__ == "__main__":
    main()
