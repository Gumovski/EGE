# Решение
res = []

def v1(x):
    a = x - 3
    b = x - 7
    c = x // 4
    if a <= 15 or b <= 15 or c <= 15:
        return True
    return False

def p1(x):
    a = x - 3
    b = x - 7
    c = x // 4
    if a <= 15 or b <= 15 or c <= 15:
        return False
    return v1(a) and v1(b) and v1(c)

for s in range(16, 200):
    if p1(s):
        res.append(s)

print(min(res))






answer = 64

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(19, 1905, answer, 'ea5d2f1c4608232e07d3aa3d998e5135'))