# Решение
res = []

def v2(x):
    a1 = x + 2
    b1 = x + 3
    a2 = x * 2
    if a1 >= 313 or b1 >= 313 or a2 >= 313:
        return True
    return False

def p2(x):
    a1 = x + 2
    b1 = x + 3
    a2 = x * 2
    if a1 >= 313 or b1 >= 313 or a2 >= 313:
        return False
    return v2(a1) and v2(b1) and v2(a2)

def v1(x):
    a1 = x + 2
    b1 = x + 3
    a2 = x * 2
    if a1 >= 313 or b1 >= 313 or a2 >= 313:
        return True
    return p2(a1) or p2(b1) or p2(a2)

def p1(x):
    a1 = x + 2
    b1 = x + 3
    a2 = x * 2
    if a1 >= 313 or b1 >= 313 or a2 >= 313:
        return False
    return v1(a1) and v1(b1) and v1(a2)

def p1_lose(x):
    a1 = x + 2
    b1 = x + 3
    a2 = x * 2
    if a1 >= 313 or b1 >= 313 or a2 >= 313:
        return False
    return v2(a1) and v2(b1) and v2(a2)

for s in range(1, 313):
    if not p1_lose(s) and p1(s):
        print(s)
        res.append(s)

print(sum(res))






answer = 301

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(21, 2101, answer, '34ed066df378efacc9b924ec161e7639'))