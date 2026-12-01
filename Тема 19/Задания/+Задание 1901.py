# Решение
res = []
def v1(x):
    a = x + 2
    b = x + 3
    c = x * 2
    if a >= 313 or b >= 313 or c >= 313:
        return True
    return False
def p1(x):
    a = x + 2
    b = x + 3
    c = x * 2
    if a >= 313 or b >= 313 or c >= 313:
        return False
    return v1(a) and v1(b) and v1(c)

for s in range(1,313):
    if p1(s):
        print(s)
        res.append(s)

print(sum(res))






answer = 311

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(19, 1901, answer, '9dfcd5e558dfa04aaf37f137a1d9d3e5'))