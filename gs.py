import sympy
from sympy import *
from sympy.abc import x, y, z


def inte():
    print(integrate(x ** 2, (x, 1, 2)))  # 计算微积分


def ser():
    ex = sin(x)
    for i in range(9):
        r1 = ex.series(x, 0, i).removeO()  # 把级数展开成级数
        print(r1)


def compe():
    es = fps(exp(-3 * x))
    f1 = es.integrate(x).truncate()  # 把级数展开成幂级数
    print(f1)


def serTF():
    su = Sum((-1) ** (x - 1) / 2 ** x, (x, 1, sympy.oo)).is_convergent()  # 判断级数的敛散性
    print(su)


def four():
    f = x
    s = fourier_series(f, (x, -pi, pi))  # 傅里叶级数展开
    s1 = s.truncate(n=3)
    print(s1)


def lam():
    x=Symbol('x')
    y=Symbol('y')
    f =x*cos(y)-sin(x+y)-0
    print(idiff(f,x))


lam()
