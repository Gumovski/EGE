# Решение
def p2(x):
    a = (x + 2)
    b = (x + 3)
    c = (x * 2)
    if a >= 313 or b >= 313 or c >= 313:
        return True
    return False
def v1(x):
    a = (x+2)
    b = (x+3)
    c = (x*2)
    if a >= 313 or b >= 313 or c >= 313:
        return False
    return p2(a) and p2(b) and p2(c)

def p1(x):
    a = (x+2)
    b = (x+3)
    c = (x * 2)

    if a >= 313 or b >= 313 or c >= 313:
        return False
    return v1(a) or v1(b) or v1(c)

for s in range(1,313):
    if not p2(s) and p1(s):
        print(s)






answer1 = 78
answer2 = 154

#

from tests.conftest import result_register
if answer1 is not Ellipsis and answer2 is not Ellipsis:
    print(result_register(20, 2001, f'{answer1} {answer2}', '7f19aee529865f43adbed8aeffe7ac33'))