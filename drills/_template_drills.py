"""
Drill Set N - TOPIC
===================

Copy this file, rename it NN_topic_drills.py, and fill in the drills.

  1. Replace every  ...  with a  return  statement.
  2. Run it often:   python drills/NN_topic_drills.py
  3. Keep going until it prints  All drills clear.

  +  correct        x  wrong answer        .  not written yet
"""

from _runner import run


def d01():
    """Say here, in one sentence, exactly what to return. Example: return 42."""
    ...


def d02(value):
    """Drills can take arguments. State an example in the docstring.

    d02(5) should give 25.
    """
    ...


# --- Scoring. Do not edit below this line. --------------------------------
#
#   ("d01", (),      expected)        calls d01()
#   ("d02", (5,),    expected)        calls d02(5)
#   ("d03", (2, 3),  expected)        calls d03(2, 3)
#
# Floats are compared with a small tolerance, so 0.1 + 0.2 style answers pass.

CHECKS = [
    ("d01", (),    42),
    ("d02", (5,),  25),
]

if __name__ == "__main__":
    run(globals(), CHECKS, "Drill Set N - TOPIC")
