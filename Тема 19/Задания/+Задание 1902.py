# Решение
res = []
def v1(x):
    a = x + 2
    b = x + 3
    c = x * 2
    if a >= 113 or b >=  113 or c >=  113:
        return True
    return False
def p1(x):
    a = x + 2
    b = x + 3
    c = x * 2
    if a >=  113 or b >= 113 or c >=  113:
        return False
    return v1(a) and v1(b) and v1(c)

for s in range(1, 113):
    if p1(s):
        print(s)
        res.append(s)







answer = 55

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(19, 1902, answer, 'b53b3a3d6ab90ce0268229151c9bde11'))