# The function step is redefined after twice has been defined.
# Static: twice uses the first step. Dynamic: twice uses the second step.
# expect ast: (fun step x (+ x 1) (fun twice x (call step (call step x)) (fun step x (* x 10) (call twice 3))))
# expect check: OK
# expect static: 5
# expect dynamic: 300
let fun step(x) = x + 1 in
let fun twice(x) = step(step(x)) in
let fun step(x) = x * 10 in
twice(3)
