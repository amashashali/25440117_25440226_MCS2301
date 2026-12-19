# The type checker follows static scoping, where f uses x = 1.
# Under dynamic scoping f finds x = true, so n + x fails at run time.
# expect ast: (let x 1 (fun f n (+ n x) (let x true (call f 1))))
# expect check: OK
# expect static: 2
# expect dynamic: RUNTIME ERROR: '+' needs an int, found a bool
let x = 1 in
let fun f(n) = n + x in
let x = true in
f(1)
