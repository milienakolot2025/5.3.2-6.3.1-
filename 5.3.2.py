from math import gcd

class Rational:
    def __init__(self, numerator=0, denominator=1):

        if isinstance(numerator, Rational):
            self.n = numerator.n
            self.d = numerator.d
            return

        if isinstance(numerator, str):
            s = numerator.strip()
            if '/' in s:
                parts = s.split('/')
                numerator = int(parts[0])
                denominator = int(parts[1])
            else:
                numerator = int(s)
                denominator = 1
        if denominator == 0:
            raise ValueError("Знаменник не може дорівнювати нулю")
        self.n = int(numerator)
        self.d = int(denominator)
        self._reduce()
    def _reduce(self):
        g = gcd(self.n, self.d)
        self.n //= g
        self.d //= g
        if self.d < 0:
            self.n *= -1
            self.d *= -1

    def __add__(self, other):
        if isinstance(other, int):
            other = Rational(other)
        if not isinstance(other, Rational):
            raise TypeError("Неможливо додати")
        n = self.n * other.d + other.n * self.d
        d = self.d * other.d
        return Rational(n, d)
    def __radd__(self, other):
        return self + other
    def __sub__(self, other):
        if isinstance(other, int):
            other = Rational(other)
        if not isinstance(other, Rational):
            raise TypeError("Неможливо відняти")
        n = self.n * other.d - other.n * self.d
        d = self.d * other.d
        return Rational(n, d)
    def __rsub__(self, other):
        return Rational(other) - self
    def __mul__(self, other):
        if isinstance(other, int):
            other = Rational(other)
        if not isinstance(other, Rational):
            raise TypeError("Неможливо множити")
        n = self.n * other.n
        d = self.d * other.d
        return Rational(n, d)
    def __rmul__(self, other):
        return self * other
    def __truediv__(self, other):
        if isinstance(other, int):
            other = Rational(other)
        if not isinstance(other, Rational):
            raise TypeError("Неможливо ділити")
        if other.n == 0:
            raise ZeroDivisionError("Ділення на нуль")
        n = self.n * other.d
        d = self.d * other.n
        return Rational(n, d)
    def __rtruediv__(self, other):
        return Rational(other) / self
    def __call__(self):
        return self.n / self.d
    def __getitem__(self, key):
        if key == "n":
            return self.n
        if key == "d":
            return self.d
        raise KeyError("Ключ має бути 'n' або 'd'")
    def __setitem__(self, key, value):
        if key == "n":
            self.n = int(value)
        elif key == "d":
            if value == 0:
                raise ValueError("Знаменник не може бути 0")
            self.d = int(value)
        else:
            raise KeyError("Ключ має бути 'n' або 'd'")
        self._reduce()
    def __str__(self):
        if self.d == 1:
            return str(self.n)
        return f"{self.n}/{self.d}"
    def __repr__(self):
        return str(self)

class RationalList:
    def __init__(self):
        self.data = []
    def __getitem__(self, index):
        return self.data[index]
    def __setitem__(self, index, value):
        if isinstance(value, int):
            value = Rational(value)
        if not isinstance(value, Rational):
            raise TypeError("Можна зберігати лише Rational")
        self.data[index] = value
    def __len__(self):
        return len(self.data)
    def append(self, value):
        if isinstance(value, int):
            value = Rational(value)
        if not isinstance(value, Rational):
            raise TypeError("Можна додавати лише Rational")
        self.data.append(value)
    def __add__(self, other):
        result = RationalList()
        for x in self.data:
            result.append(x)
        if isinstance(other, RationalList):
            for x in other.data:
                result.append(x)
        elif isinstance(other, Rational):
            result.append(other)
        elif isinstance(other, int):
            result.append(Rational(other))
        else:
            raise TypeError("Неправильний тип")
        return result
    def __iadd__(self, other):
        if isinstance(other, RationalList):
            for x in other.data:
                self.append(x)
        elif isinstance(other, Rational):
            self.append(other)
        elif isinstance(other, int):
            self.append(Rational(other))
        else:
            raise TypeError("Неправильний тип")
        return self
    def __str__(self):
        return str(self.data)

def read_rational_list(filename):
    rlist = RationalList()
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            numbers = line.split()
            for num in numbers:
                rlist += Rational(num)
    return rlist
def sum_rationals(rlist):
    total = Rational(0)
    for i in range(len(rlist)):
        total += rlist[i]
    return total

files = ["input01.txt", "input02.txt", "input03.txt"]
for fname in files:
    try:
        rlist = read_rational_list(fname)
        print("Файл:", fname)
        print("Список:", rlist)
        total = sum_rationals(rlist)
        print("Сума =", total)
        print("Десятковий вигляд =", total())
        print("-" * 40)
    except FileNotFoundError:
        print("Файл не знайдено:", fname)