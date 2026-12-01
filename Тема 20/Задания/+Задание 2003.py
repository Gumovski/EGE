# Решение
res = []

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
        return True
    return False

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
        return False
    return p2(a) and p2(b) and p2(c) and p2(d)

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
    return v1(a) or v1(b) or v1(c) or v1(d)

for s in range(20, 200):
    if not p2(s) and p1(s):
        print(s)
        res.append(s)






answer1 = 40
answer2 = 43

#

from tests.conftest import result_register
if answer1 is not Ellipsis and answer2 is not Ellipsis:
    print(result_register(20, 2003, f'{answer1} {answer2}', '593697ada77fb63ca3472e9b465e09a6'))