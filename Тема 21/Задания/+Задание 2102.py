# Решение
res = []

def move(x):
    h = []
    for k in range(1, x + 1):
        if x % k == 0:
            h.append(x + k)
    return h

def v2(x):
    if any(m >= 112 for m in move(x)):
        return True
    return False

def p2(x):
    if any(m >= 112 for m in move(x)):
        return False
    return all(v2(m) for m in move(x))

def v1(x):
    if any(m >= 112 for m in move(x)):
        return False
    return any(p2(m) for m in move(x))

def p1(x):
    if any(m >= 112 for m in move(x)):
        return False
    return all(v2(m) or v1(m) for m in move(x))

def p1_lose(x):
    if any(m >= 112 for m in move(x)):
        return False
    return all(v2(m) for m in move(x))

for s in range(1, 112):
    if not p1_lose(s) and p1(s):
        res.append(s)

print(min(res))






answer = 43

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(21, 2102, answer, '17e62166fc8586dfa4d1bc0e1742c08b'))