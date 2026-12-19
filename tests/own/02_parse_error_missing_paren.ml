# Missing ')' after the parameter of a function
# expect ast: PARSE ERROR at 3:16
let fun half(n = n / 2 in
half(10)
