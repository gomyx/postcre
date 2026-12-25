# postcre

Clock page CLK2612250830A, published 2026-12-25 08:30 UTC.

A fence post wobbles far less when the hole is about three times as wide as the timber going into it.

`postcre` answers one question from the command line: the litres of concrete to set a post in a round hole. Python 3 is the only requirement.

## What it does not do

`postcre` reads its arguments, prints one line and stops. Nothing is saved and no connection is made. A wrong argument count shows the usage text; a word where a number belongs raises ValueError.

## Worked values

These figures came out of `postcre.py` itself, holding post_cm at 10.

| hole_cm | depth_cm | postcre says |
|---|---|---|
| 20 | 40 | 9.4 litres of concrete |
| 20 | 50 | 11.8 litres of concrete |
| 20 | 60 | 14.1 litres of concrete |
| 20 | 75 | 17.7 litres of concrete |
| 20 | 90 | 21.2 litres of concrete |
| 25 | 40 | 16.5 litres of concrete |
| 25 | 50 | 20.6 litres of concrete |
| 25 | 60 | 24.7 litres of concrete |
| 25 | 75 | 30.9 litres of concrete |
| 25 | 90 | 37.1 litres of concrete |
| 30 | 40 | 25.1 litres of concrete |
| 30 | 50 | 31.4 litres of concrete |
| 30 | 60 | 37.7 litres of concrete |
| 30 | 75 | 47.1 litres of concrete |
| 30 | 90 | 56.5 litres of concrete |
| 35 | 40 | 35.3 litres of concrete |
| 35 | 50 | 44.2 litres of concrete |
| 35 | 60 | 53.0 litres of concrete |
| 35 | 75 | 66.3 litres of concrete |
| 35 | 90 | 79.5 litres of concrete |
| 40 | 40 | 47.1 litres of concrete |
| 40 | 50 | 58.9 litres of concrete |
| 40 | 60 | 70.7 litres of concrete |
| 40 | 75 | 88.4 litres of concrete |
| 40 | 90 | 106.0 litres of concrete |

## Assumptions

The post is treated as round and its buried volume is taken away from the hole. A square post displaces a little more than this assumes.

## From Python

`calc` in `postcre.py` returns the bare number, so other code can use it:

```python
>>> from postcre import calc
>>> calc(30.0, 60.0, 10.0)
37.7
```

## Session transcript

Here is `postcre` at a shell prompt, one call per grid row.

```console
$ python3 postcre.py 20 40 10
9.4 litres of concrete
$ python3 postcre.py 20 50 10
11.8 litres of concrete
$ python3 postcre.py 20 60 10
14.1 litres of concrete
$ python3 postcre.py 20 75 10
17.7 litres of concrete
$ python3 postcre.py 20 90 10
21.2 litres of concrete
$ python3 postcre.py 25 40 10
16.5 litres of concrete
$ python3 postcre.py 25 50 10
20.6 litres of concrete
$ python3 postcre.py 25 60 10
24.7 litres of concrete
$ python3 postcre.py 25 75 10
30.9 litres of concrete
$ python3 postcre.py 25 90 10
37.1 litres of concrete
$ python3 postcre.py 30 40 10
25.1 litres of concrete
$ python3 postcre.py 30 50 10
31.4 litres of concrete
$ python3 postcre.py 30 60 10
37.7 litres of concrete
$ python3 postcre.py 30 75 10
47.1 litres of concrete
$ python3 postcre.py 30 90 10
56.5 litres of concrete
$ python3 postcre.py 35 40 10
35.3 litres of concrete
$ python3 postcre.py 35 50 10
44.2 litres of concrete
$ python3 postcre.py 35 60 10
53.0 litres of concrete
$ python3 postcre.py 35 75 10
66.3 litres of concrete
$ python3 postcre.py 35 90 10
79.5 litres of concrete
$ python3 postcre.py 40 40 10
47.1 litres of concrete
$ python3 postcre.py 40 50 10
58.9 litres of concrete
$ python3 postcre.py 40 60 10
70.7 litres of concrete
$ python3 postcre.py 40 75 10
88.4 litres of concrete
$ python3 postcre.py 40 90 10
106.0 litres of concrete
```

## Running

One call of `postcre` looks like this:

```sh
python3 postcre.py 30 60 10
```

`postcre` prints:

```
37.7 litres of concrete
```

Pass hole_cm, depth_cm, post_cm, in that sequence, each as a number.

## The whole file

All of `postcre.py`, ready to copy:

```python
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
```
