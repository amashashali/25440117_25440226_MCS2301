# / rounds toward zero (-3) and % takes the sign of its left operand (-1)
# expect ast: (let a (- 0 7) (+ (* (/ a 2) 10) (% a 2)))
# expect check: OK
# expect static: -31
# expect dynamic: -31
let a = 0 - 7 in
a / 2 * 10 + a % 2
