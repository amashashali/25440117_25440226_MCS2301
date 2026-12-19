# A caller's parameter has the same name as a variable used in addn.
# Static: addn uses n = 100. Dynamic: addn uses n = 5, the parameter of twice.
# expect ast: (let n 100 (fun addn x (+ x n) (fun twice n (* (call addn n) 2) (call twice 5))))
# expect check: OK
# expect static: 210
# expect dynamic: 20
let n = 100 in
let fun addn(x) = x + n in
let fun twice(n) = addn(n) * 2 in
twice(5)
