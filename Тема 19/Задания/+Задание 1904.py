# Решение
res = []

def v1(x):
    a = x - 2
    b = x - 7
    c = x // 3
    if a <= 20007 or b <= 20007 or c <= 20007:
        return True
    return False

def p1(x):
    a = x - 2
    b = x - 7
    c = x // 3
    if a <= 20007 or b <= 20007 or c <= 20007:
        return False
    return v1(a) and v1(b) and v1(c)

for s in range(20008, 100000):
    if p1(s):
        res.append(s)

print(max(res))






answer = 60025

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(19, 1904, answer, '543a84894716c6c0ed6cabe60aac9945'))