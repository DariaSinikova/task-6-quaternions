import math 

class Quaternion:
    def __init__(self, a, b, c, d):
        self.q = (a, b, c, d)

    def __add__(self, other):
        a1, b1, c1, d1 = self.q
        a2, b2, c2, d2 = other.q
        return Quaternion(a1 + a2, b1 + b2, c1 + c2, d1 + d2)

    def __mul__(self, other):
        a1, b1, c1, d1 = self.q
        a2, b2, c2, d2 = other.q

        return Quaternion(
            a1*a2 - b1*b2 - c1*c2 - d1*d2,
            a1*b2 + b1*a2 + c1*d2 - d1*c2,
            a1*c2 - b1*d2 + c1*a2 + d1*b2,
            a1*d2 + b1*c2 - c1*b2 + d1*a2

        )


    def conjugate(self):
        a, b, c, d = self.q
        return Quaternion(a, -b, -c, -d)

    def norm(self):
        a, b, c, d = self.q
        return math.sqrt(a*a + b*b + c*c + d*d)


    def __repr__(self):
        return f"Quaternion{self.q}"


q1 = Quaternion(1,2,3,4)
q2 = Quaternion(1,-2,-3,4)

print(q1 + q2)
print(q1 * q2)
print(q1.conjugate())
print(q2.norm())
