# Решение
res = []

def v2(x):
    a1 = x - 2
    b1 = x - 7
    a2 = x // 3
    if a1 <= 20007 or b1 <= 20007 or a2 <= 20007:
        return True
    return False

def p2(x):
    a1 = x - 2
    b1 = x - 7
    a2 = x // 3
    if a1 <= 20007 or b1 <= 20007 or a2 <= 20007:
        return False
    return v2(a1) and v2(b1) and v2(a2)

def v1(x):
    a1 = x - 2
    b1 = x - 7
    a2 = x // 3
    if a1 <= 20007 or b1 <= 20007 or a2 <= 20007:
        return True
    return p2(a1) or p2(b1) or p2(a2)

def p1(x):
    a1 = x - 2
    b1 = x - 7
    a2 = x // 3
    if a1 <= 20007 or b1 <= 20007 or a2 <= 20007:
        return False
    return v1(a1) and v1(b1) and v1(a2)

def p1_lose(x):
    a1 = x - 2
    b1 = x - 7
    a2 = x // 3
    if a1 <= 20007 or b1 <= 20007 or a2 <= 20007:
        return False
    return v2(a1) and v2(b1) and v2(a2)

for s in range(20008, 200000):
    if not p1_lose(s) and p1(s):
        res.append(s)

print(min(res))






answer = 60028

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(21, 2104, answer, '145ce83e87fd14eed2cea18ecfaf9758'))