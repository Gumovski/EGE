# Решение
res = []

def v2(x):
    a = x - 5
    if x % 2 == 0:
        b = x // 2
    else:
        b = a
    if x % 3 == 0:
        c = x // 3
    else:
        c = a
    if x % 2 != 0 and x % 3 != 0:
        d = x + 1
    else:
        d = a
    if a <= 19 or b <= 19 or c <= 19 or d <= 19:
        return True
    return False

def p2(x):
    a = x - 5
    if x % 2 == 0:
        b = x // 2
    else:
        b = a
    if x % 3 == 0:
        c = x // 3
    else:
        c = a
    if x % 2 != 0 and x % 3 != 0:
        d = x + 1
    else:
        d = a
    if a <= 19 or b <= 19 or c <= 19 or d <= 19:
        return False
    return v2(a) and v2(b) and v2(c) and v2(d)

def v1(x):
    a = x - 5
    if x % 2 == 0:
        b = x // 2
    else:
        b = a
    if x % 3 == 0:
        c = x // 3
    else:
        c = a
    if x % 2 != 0 and x % 3 != 0:
        d = x + 1
    else:
        d = a
    if a <= 19 or b <= 19 or c <= 19 or d <= 19:
        return True
    return p2(a) or p2(b) or p2(c) or p2(d)

def p1(x):
    a = x - 5
    if x % 2 == 0:
        b = x // 2
    else:
        b = a
    if x % 3 == 0:
        c = x // 3
    else:
        c = a
    if x % 2 != 0 and x % 3 != 0:
        d = x + 1
    else:
        d = a
    if a <= 19 or b <= 19 or c <= 19 or d <= 19:
        return False
    return v1(a) and v1(b) and v1(c) and v1(d)

def p1_lose(x):
    a = x - 5
    if x % 2 == 0:
        b = x // 2
    else:
        b = a
    if x % 3 == 0:
        c = x // 3
    else:
        c = a
    if x % 2 != 0 and x % 3 != 0:
        d = x + 1
    else:
        d = a
    if a <= 19 or b <= 19 or c <= 19 or d <= 19:
        return False
    return v2(a) and v2(b) and v2(c) and v2(d)

for s in range(20, 200):
    if not p1_lose(s) and p1(s):
        print(s)
        res.append(s)

print(min(res))






answer = 60

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(21, 2103, answer, '072b030ba126b2f4b2374f342be9ed44'))