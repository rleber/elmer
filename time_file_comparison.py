# Test a file comparison

import filecmp
import time
from contextlib import contextmanager

REPEATS = 100000
FILE1 =  "/Users/richard/My Drive/Personal/P-Touch/Lego Labels/Part Labels/Part Labels with Icons/3563 1x2x2-3 Double Curve.lbx"
FILE2 =  "/Users/richard/My Drive/Personal/P-Touch/Lego Labels/Part Labels/Part Labels with Icons/3563 1x2x2-3 Double Curve.lbx"

@contextmanager
def measureTime(title):
  t1 = time.perf_counter()
  yield
  t2 = time.perf_counter()
  print(f"{title} takes {(t2-t1):.2f} seconds")

with measureTime(f"{REPEATS} shallow file comparisons"):
  for _ in range(REPEATS):
    filecmp.cmp(FILE1, FILE2)

with measureTime(f"{REPEATS} deep file comparisons"):
  for _ in range(REPEATS):
    filecmp.cmp(FILE1, FILE2, shallow=False)
