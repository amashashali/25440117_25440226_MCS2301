# Test sentence 1: ^ is left-associative, so this is ((2 ^ 3) ^ 2 - 4) - 1 * 7
# expect ast: (- (- (^ (^ 2 3) 2) 4) (* 1 7))
# expect check: OK
# expect static: 53
# expect dynamic: 53
2 ^ 3 ^ 2 - 4 - 1 * 7
