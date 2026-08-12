"""
Drill Set 2 - Numbers
=====================

HOW TO USE THIS FILE

  1. Replace every  ...  with a  return  statement that does what the
     docstring asks. Do not rename the functions.
  2. Run the file often - after every three or four drills, not once at
     the end:

         python drills/02_numbers_drills.py

  3. Keep fixing until it prints  All drills clear.

  +  correct        x  wrong answer        .  not written yet

A wrong answer found 30 seconds after you wrote it is a typo.
The same answer found an hour later is a mystery.
"""

from _runner import run


# --- Arithmetic -----------------------------------------------------------

def d01():
    """Return the sum of 10 and 3."""
    ...


def d02():
    """Return 10 divided by 3 using true division."""
    ...


def d03():
    """Return only the whole part of 17 divided by 5."""
    ...


def d04():
    """Return the remainder when 17 is divided by 5."""
    ...


def d05():
    """Return 2 raised to the power 10."""
    ...


def d06():
    """Return the result of 2 + 3 * 4 (let Python decide the order)."""
    ...


# --- Types ----------------------------------------------------------------

def d07():
    """Return the type of the value 5.0 (return the type itself, not text)."""
    ...


def d08():
    """Return the type of the value 10 / 2. Think before you answer."""
    ...


# --- Converting -----------------------------------------------------------

def d09():
    """Convert the string "42" into an integer and return it."""
    ...


def d10():
    """Convert the integer 7 into a float and return it."""
    ...


def d11():
    """Return 9.99 truncated to a whole number. Do not round it."""
    ...


def d12():
    """Return 3.567 rounded to two decimal places."""
    ...


# --- Built-in functions ---------------------------------------------------

def d13():
    """Return the absolute value of -25."""
    ...


def d14():
    """Return the largest of 4, 9 and 2."""
    ...


def d15():
    """Return the total of the list [10, 20, 30]."""
    ...


def d16(minutes):
    """Given a number of minutes, return (hours, remaining_minutes).

    d16(200) should give (3, 20).
    """
    ...


# --- Small real problems --------------------------------------------------

def d17(price):
    """Add 5% GST to price and return the result rounded to 2 decimal places.

    d17(590) should give 619.5
    """
    ...


def d18(n):
    """Return True if n is an even number, otherwise False.

    Use the remainder operator, not a list of even numbers.
    """
    ...


def d19():
    """Return whether 0.1 + 0.2 equals 0.3 when both are rounded to 2 places."""
    ...


def d20():
    """Return the truthiness of the number 0 as a bool."""
    ...


# --- Scoring. Do not edit below this line. --------------------------------

CHECKS = [
    ("d01", (),        13),
    ("d02", (),        3.3333333333333335),
    ("d03", (),        3),
    ("d04", (),        2),
    ("d05", (),        1024),
    ("d06", (),        14),
    ("d07", (),        float),
    ("d08", (),        float),
    ("d09", (),        42),
    ("d10", (),        7.0),
    ("d11", (),        9),
    ("d12", (),        3.57),
    ("d13", (),        25),
    ("d14", (),        9),
    ("d15", (),        60),
    ("d16", (200,),    (3, 20)),
    ("d17", (590,),    619.5),
    ("d18", (14,),     True),
    ("d19", (),        True),
    ("d20", (),        False),
]

if __name__ == "__main__":
    run(globals(), CHECKS, "Drill Set 2 - Numbers")
