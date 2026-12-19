# Comparisons are non-associative, so a second < is not allowed
# expect ast: PARSE ERROR at 4:7
let x = 2 in
1 < x < 3
