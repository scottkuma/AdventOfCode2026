# Notes on Day 3 Puzzle 1

Squares can be defined by:
- loop through each row, stopping at the next-to-last row (see top-left corners comment below)
- loop through locations on each row, looking for "top left corners."  This means you loop through len-1 (since the last tree in a row can't be a "top left corner", stopping on each tree, taking note of the row & col index numbers. This forms the "top left" corner of the 
  For each tree on the rest of the row:
	- Note the row & column numbers of the T of the 'side' of the square between the first and second trees.


a Top Left coordinates = R, C
b Top Right coordinates = R, C + n where n > 0
c Bottom Left coordinates = R + n, C
d Bottom Right coordinates = R + n, C + n