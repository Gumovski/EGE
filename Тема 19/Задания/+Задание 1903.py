# Решение
res = []
def v1(x):
    a = x - 5
    if x % 2 == 0:
        b = x // 2
    else:
        b = a
    if x % 3 == 0:
        c = x //3
    else:
        c = a
    if x % 2 != 0 and x % 3 != 0:
        d = x + 1
    else:
        d = a
    if a <= 19 or b <= 19 or c<= 19 or d <= 19:
        return True
    return False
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
    if a <= 19 or b <= 19 or c<= 19 or d <= 19:
        return False
    return v1(a) and v1(b) and v1(c) and v1(d)

for s in range(20,200):
    if p1(s):
        print(s)
        res.append(s)






answer = 25

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(19, 1903, answer, '8e296a067a37563370ded05f5a3bf3ec'))