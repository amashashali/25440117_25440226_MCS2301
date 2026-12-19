# Type-correct, but the divisor is 0 when share(4) is called
# expect ast: (fun share n (/ 100 (- n 4)) (call share 4))
# expect check: OK
# expect static: RUNTIME ERROR: division by zero
# expect dynamic: RUNTIME ERROR: division by zero
let fun share(n) = 100 / (n - 4) in
share(4)
