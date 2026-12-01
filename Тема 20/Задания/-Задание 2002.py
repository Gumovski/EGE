# Решение
res = []

def p2(x):
    a = x + 2
    b = x + 3
    c = x * 2
    if a >= 113 or b >= 113 or c >= 113:
        return True
    return False

def v1(x):
    a = x + 2
    b = x + 3
    c = x * 2
    if a >= 113 or b >= 113 or c >= 113:
        return False
    return p2(a) and p2(b) and p2(c)

def p1(x):
    a = x + 2
    b = x + 3
    c = x * 2
    if a >= 113 or b >= 113 or c >= 113:
        return False
    return v1(a) or v1(b) or v1(c)

for s in range(1, 113):
    if not p2(s) and p1(s):
        print(s)
        res.append(s)






answer1 = 28
answer2 = 54

#

from tests.conftest import result_register
if answer1 is not Ellipsis and answer2 is not Ellipsis:
    print(result_register(20, 2002, f'{answer1} {answer2}', '92b7c31342bda77734e34f3f8a88b9fa'))