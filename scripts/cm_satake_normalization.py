"""Exact audit of Proposition 6.3 normalization.

Use q = s^2, with s representing sqrt(q).
Polynomials use keys (power of s, power of e).
"""

def add(*polys):
    result = {}
    for p in polys:
        for key, value in p.items():
            result[key] = result.get(key, 0) + value
    return {k:v for k,v in result.items() if v}


def mul(a,b):
    result = {}
    for (i,j),x in a.items():
        for (k,l),y in b.items():
            key = (i+k,j+l)
            result[key] = result.get(key,0) + x*y
    return {k:v for k,v in result.items() if v}


q = {(2,0):1}
s = {(1,0):1}
s_inv = {(-1,0):1}
e = {(0,1):1}

# b1 = q^(-3/2) * e * b0
ratio = {(-3,1):1}

# Independently reconstructed coefficients
t1 = add(
    {(3,0):1,(1,0):1},
    mul({(5,0):1},ratio)
)

t2 = add(
    q,
    mul({(6,0):1,(4,0):1},ratio)
)

# Claimed Satake expressions
expected1 = mul(q,add(s,s_inv,e))

expected2 = mul(q,add(
    mul(s,s_inv),
    mul(s,e),
    mul(s_inv,e)
))

assert t1 == expected1
assert t2 == expected2

# Alternative coefficients from extracted text
extracted1 = add(
    {(3,0):1,(1,0):1},
    mul({(4,0):1},ratio)
)

extracted2 = add(
    q,
    mul({(4,0):1,(2,0):1},ratio)
)

assert extracted1 != expected1
assert extracted2 != expected2

print("Corrected T1 normalization: PASS")
print("Corrected T2 normalization: PASS")
print("Extracted T1 discrepancy: CONFIRMED")
print("Extracted T2 discrepancy: CONFIRMED")
print("Symbolic audit: PASS")
