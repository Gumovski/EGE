# Решение
res = []

def p2(x):
    a = x - 3
    b = x - 7
    c = x // 4
    if a <= 15 or b <= 15 or c <= 15:
        return True
    return False

def v1(x):
    a = x - 3
    b = x - 7
    c = x // 4
    if a <= 15 or b <= 15 or c <= 15:
        return False
    return p2(a) and p2(b) and p2(c)

def p1(x):
    a = x - 3
    b = x - 7
    c = x // 4
    if a <= 15 or b <= 15 or c <= 15:
        return False
    return v1(a) or v1(b) or v1(c)

for s in range(16, 500):
    if not p2(s) and p1(s):
        res.append(s)

print(res[0], res[1])






answer1 = 67
answer2 = 68

#

from tests.conftest import result_register
if answer1 is not Ellipsis and answer2 is not Ellipsis:
    print(result_register(20, 2005, f'{answer1} {answer2}', 'baea15b2f826d9bc6604da84fd16f9cd'))