# Решение
res = []

def move(x):
    h = []
    for k in range(1, x + 1):
        if x % k == 0:
            h.append(x + k)
    return h

def p2(x):
    if any(m >= 112 for m in move(x)):
        return True
    return False

def v1(x):
    if any(m >= 112 for m in move(x)):
        return False
    return all(p2(m) for m in move(x))

def p1(x):
    if any(m >= 112 for m in move(x)):
        return False
    return any(v1(m) for m in move(x))

for s in range(1, 112):
    if not p2(s) and p1(s):
        res.append(s)

print(min(res), max(res))

answer1 = 44
answer2 = 54

#

from tests.conftest import result_register
if answer1 is not Ellipsis and answer2 is not Ellipsis:
    print(result_register(20, 2002, f'{answer1} {answer2}', '92b7c31342bda77734e34f3f8a88b9fa'))