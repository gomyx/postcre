#!/usr/bin/env python3
"""postcre: litres of concrete to set a post in a round hole."""
import sys
from math import pi


def calc(hole_cm, depth_cm, post_cm):
    """postcre takes hole_cm, depth_cm, post_cm."""
    return round(pi*((hole_cm/2)**2-(post_cm/2)**2)*depth_cm/1000, 1)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: postcre.py hole_cm depth_cm post_cm")
    postcre_in = [float(x) for x in sys.argv[1:]]
    print(calc(*postcre_in), "litres of concrete")
