# Решение
res = []

def p2(x):
    a = x - 2
    b = x - 7
    c = x // 3
    if a <= 20007 or b <= 20007 or c <= 20007:
        return True
    return False

def v1(x):
    a = x - 2
    b = x - 7
    c = x // 3
    if a <= 20007 or b <= 20007 or c <= 20007:
        return False
    return p2(a) and p2(b) and p2(c)

def p1(x):
    a = x - 2
    b = x - 7
    c = x // 3
    if a <= 20007 or b <= 20007 or c <= 20007:
        return False
    return v1(a) or v1(b) or v1(c)

for s in range(20008, 100000):
    if not p2(s) and p1(s):
        res.append(s)

print(res[0], res[1])






answer1 = 60026
answer2 = 60027

#

from tests.conftest import result_register
if answer1 is not Ellipsis and answer2 is not Ellipsis:
    print(result_register(20, 2004, f'{answer1} {answer2}', '2d18a60f2dac95ca869006f0695ce088'))