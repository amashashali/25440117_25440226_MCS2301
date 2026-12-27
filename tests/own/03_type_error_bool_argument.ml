# A function takes an int, but 3 < 4 is a bool
# expect ast: (fun double n (* n 2) (call double (< 3 4)))
# expect check: TYPE ERROR: argument of 'double' must be int, found bool
let fun double(n) = n * 2 in
double(3 < 4)
