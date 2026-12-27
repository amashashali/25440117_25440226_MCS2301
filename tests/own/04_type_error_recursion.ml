# Functions are not recursive, so sum is not visible in its own body
# expect ast: (fun sum n (if (< n 1) 0 (+ n (call sum (- n 1)))) (call sum 3))
# expect check: TYPE ERROR: undeclared function 'sum'
let fun sum(n) = if n < 1 then 0 else n + sum(n - 1) in
sum(3)
