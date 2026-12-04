import math

a1 = 0.9
a2 = 0.9
x = [0.8, 0.8, 1.0, 1.0, 1.0, 0.5, 0.0, 0.0, 0.4]
y = [0.5, 1.0, 1.0, 0.5, 0.0, 0.0, 0.0, 0.5, 1.0]

x0 = 0.4
y0 = 1.0
alpha = -33
alpha = math.radians(alpha)

for i in range(len(x)):
    dx = x[i] - x0
    dy = y[i] - y0

    X = dx * math.cos(alpha) - dy * math.sin(alpha)
    Y = (a1 + a2) + dx * math.sin(alpha) + dy * math.cos(alpha)
    r = math.hypot(X, Y)

    a = math.atan2(-X, Y)

    c1 = (a1 ** 2 + r ** 2 - a2 ** 2) / (2 * a1 * r)
    c2 = (a2 ** 2 + r ** 2 - a1 ** 2) / (2 * a2 * r)
    g1 = math.acos(max(-1, min(1, c1)))
    g2 = math.acos(max(-1, min(1, c2)))

    ARM = 1

    q1 = a - ARM * g1
    q2 = ARM * (g1 + g2)

    print(f"X ={X:7.4f}, Y ={Y:7.4f}, q1 = {q1:7.4f}, q2 = {q2:7.4f}")