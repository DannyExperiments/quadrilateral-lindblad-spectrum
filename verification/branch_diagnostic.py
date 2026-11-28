"""Replay exact rational checks on finite samples of the normalized branch algebra."""
from fractions import Fraction as F


def main():
    samples = 0
    linear_admissible = 0
    for rate in (F(1, 2), F(1), F(2), F(5)):
        for k in range(-24, 25):
            u = F(k, 24)
            c = (1 - u*u) / (1 + u*u)
            s = 2*u / (1 + u*u)
            assert c*c + s*s == 1
            t = s / rate
            a, b = 2 * (rate*c + s), 2 * (rate*c - s)
            assert max(abs(a), abs(b)) / (2*rate) == abs(c) + abs(t)
            assert c*c + t*t <= (abs(c) + abs(t))**2
            assert c*c*(1-c*c) + t*t >= 0
            for x in (F(-2), F(-1), F(-1, 3), F(1), F(5, 2)):
                polynomial = x**3 - (2*c*c-1)*x*x - (c*c-t*t)*x + c*c+t*t
                factored = (x+1)*(x*x-2*c*c*x+c*c+t*t)
                assert polynomial == factored
            if abs(c) + abs(t) < 1:
                linear_admissible += 1
                z = -6*rate - 2*rate*c*c + 2*rate*t*t
                assert -8*rate < z < -4*rate
            samples += 1
    assert -6*2 + 2*2*F(1, 2)**2 == -11
    print(f'{samples} exact rational samples and {5*samples} factorization evaluations passed')
    print(f'{linear_admissible} admissible X=-1 samples gave real z strictly between -8G and -4G')
    print('G=2, q=pi: free vertical segment at Re z=-8 and additional fiber value z=-11')


if __name__ == '__main__':
    main()
