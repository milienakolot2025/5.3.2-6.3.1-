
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
                a, b = s.split('/')
                numerator = int(a)
                denominator = int(b)
            else:
                numerator = int(s)
                denominator = 1
        if denominator == 0:
            raise ValueError("Знаменник не може бути 0")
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
        n = self.n * other.d + other.n * self.d
        d = self.d * other.d
        return Rational(n, d)
    def __radd__(self, other):
        return self + other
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
    def __call__(self):
        return self.n / self.d
    def __str__(self):
        if self.d == 1:
            return str(self.n)
        return f"{self.n}/{self.d}"
    def __repr__(self):
        return str(self)

class RationalListIterator:
    def __init__(self, data):
        self.sorted_data = sorted(
            data,
            key=lambda x: (-x["d"], -x["n"])
        )
        self.index = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.index >= len(self.sorted_data):
            raise StopIteration
        value = self.sorted_data[self.index]
        self.index += 1
        return value

class RationalList:
    def __init__(self):
        self.data = []
    def append(self, value):
        if isinstance(value, int):
            value = Rational(value)
        if not isinstance(value, Rational):
            raise TypeError("Дозволені лише Rational")
        self.data.append(value)
    def __getitem__(self, index):
        return self.data[index]
    def __setitem__(self, index, value):
        if isinstance(value, int):
            value = Rational(value)
        if not isinstance(value, Rational):
            raise TypeError("Дозволені лише Rational")
        self.data[index] = value

    def __len__(self):
        return len(self.data)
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
    def __iter__(self):
        return RationalListIterator(self.data)
    def __str__(self):
        return str(self.data)

def read_rational_list(filename):
    rlist = RationalList()
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            nums = line.split()
            for num in nums:
                rlist.append(Rational(num))
    return rlist

files = ["input01.txt", "input02.txt", "input03.txt"]
for fname in files:
    try:
        rlist = read_rational_list(fname)
        print("Файл:", fname)
        print("Раціональні числа:")
        for x in rlist:
            print(x)
        print("-" * 40)
    except FileNotFoundError:
        print("Файл не знайдено:", fname)