# Both arguments of max must be ints
# expect ast: (max (% 7 2) true)
# expect check: TYPE ERROR: second argument of 'max' must be int, found bool
max(7 % 2, true)
