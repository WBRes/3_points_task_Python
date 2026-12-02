import math

def robot_choose(x, y, x_velocity, y_velocity, x_acceleration, y_acceleration, q1, q2, q1_velocity, q2_velocity,
                 q1_acceleration, q2_acceleration):
    print("Какого робота выбираете?\n1 - цилиндр\n2 - Колер")
    chosen_r = int(input())
    print("Какую кинематическую задачу решаем?\n1 - прямую\n2 - обратную")
    chosen_t = int(input())
    print("Если хотите дефолтные значения для симуляции, введите 1, иначе что-то другое")
    custom = input()
    a1, a2 = 50.0, 50.0
    if custom != "1":
        x, y, x_velocity, y_velocity, x_acceleration, y_acceleration, q1, q2, q1_velocity, q2_velocity,\
            q1_acceleration, q2_acceleration = robot_choose_logic1(chosen_t, x, y, x_velocity, y_velocity,
                                                                   x_acceleration, y_acceleration, q1, q2, q1_velocity,
                                                                   q2_velocity, q1_acceleration, q2_acceleration)
        if chosen_r == 1:
            a1 = float(input("Длина первого звена a1 = "))
        else:
            a2 = float(input("Длина второго звена a2 = "))
    if chosen_r == 1:
        print("\n\n\nКоординаты")
        robot_cylinder(chosen_t, a1, q1=q1, q2=q2, x=x, y=y)
        print("\n\n\nСкорости")
        robot_cylinder_velocity(chosen_t, a1=a1, q1=q1, q2=q2, q1_velocity=q1_velocity, q2_velocity=q2_velocity,
                                x=x, y=y, x_velocity=x_velocity, y_velocity=y_velocity)
        print("\n\n\nУскорения")
        robot_cylinder_acceleration(chosen_t, a1=a1, q1=q1, q2=q2, q1_velocity=q1_velocity, q2_velocity=q2_velocity,
                                    q1_acceleration=q1_acceleration, q2_acceleration=q2_acceleration,
                                    x=x, y=y, x_velocity=x_velocity, y_velocity=y_velocity,
                                    x_acceleration=x_acceleration, y_acceleration=y_acceleration)
    elif chosen_r == 2:
        print("\n\n\nКоординаты")
        robot_coler(chosen_t, a2, q1=q1, q2=q2, x=x, y=y)
        print("\n\n\nСкорости")
        robot_coler_velocity(chosen_t, a2=a2, q1=q1, q2=q2, q1_velocity=q1_velocity, q2_velocity=q2_velocity,
                             x=x, y=y, x_velocity=x_velocity, y_velocity=y_velocity)
        print("\n\n\nУскорения")
        robot_coler_acceleration(chosen_t, a2=a2, q1=q1, q2=q2, q1_velocity=q1_velocity, q2_velocity=q2_velocity,
                                 q1_acceleration=q1_acceleration, q2_acceleration=q2_acceleration,
                                 x=x, y=y, x_velocity=x_velocity, y_velocity=y_velocity,
                                 x_acceleration=x_acceleration, y_acceleration=y_acceleration)

def robot_choose_logic1(chosen_t, x, y, x_velocity, y_velocity, x_acceleration, y_acceleration, q1, q2, q1_velocity,
                        q2_velocity, q1_acceleration, q2_acceleration):
    if chosen_t == 1:
        q1 = []
        q2 = []
        q1_velocity = []
        q2_velocity = []
        q1_acceleration = []
        q2_acceleration = []
        print("Введите 3 конфигурации")
        for i in range(3):
            q1.append(float(input(f"q1_{i} = ")))
            q2.append(float(input(f"q2_{i} = ")))
        print("Введите 3 скорости")
        for i in range(3):
            q1_velocity.append(float(input(f"q1_derivative{i} = ")))
            q2_velocity.append(float(input(f"q2_derivative{i} = ")))
        print("Введите 3 ускорения")
        for i in range(3):
            q1_acceleration.append(float(input(f"q1_acceleration{i} = ")))
            q2_acceleration.append(float(input(f"q2_acceleration{i} = ")))
    else:
        x = []
        y = []
        x_velocity = []
        y_velocity = []
        x_acceleration = []
        y_acceleration = []
        print("Введите координаты 3-ёх точек")
        for i in range(3):
            x.append(float(input(f"x{i} = ")))
            y.append(float(input(f"y{i} = ")))
        print("Введите 3 скорости")
        for i in range(3):
            x_velocity.append(float(input(f"x_velocity{i} = ")))
            y_velocity.append(float(input(f"y_velocity{i} = ")))
        print("Введите 3 ускорения")
        for i in range(3):
            x_acceleration.append(float(input(f"x_acceleration{i} = ")))
            y_acceleration.append(float(input(f"y_acceleration{i} = ")))
    return x, y, x_velocity, y_velocity, x_acceleration, y_acceleration, q1, q2, q1_velocity, q2_velocity,\
        q1_acceleration, q2_acceleration

def robot_cylinder(chosen_t=2, a1=50,
                   q1=[73.61045966596522, 73.61045966596522, -3.21548399174821, -79.01934998982645],
                   q2=[-14.559909706661301, -14.559909706661301, 39.140338792266206, 18.249542123006222],
                   x=[-34, 5, 67], y=[10, 89, 13]):
    a1 = abs(a1)
    if chosen_t == 1:
        x = []
        y = []
        for i in range(len(q1)):
            print(f"Для {i + 1} конфигурации")
            q1_rad = math.radians(q1[i])
            y.append((a1 + q2[i]) * math.cos(q1_rad))
            x.append(-(a1 + q2[i]) * math.sin(q1_rad))
            print(f"x = {x[i]}")
            print(f"y = {y[i]}")
            print(f"(При q1 = {q1[i]}, q2 = {q2[i]})")
            print("=====================")
        return x, y
    elif chosen_t == 2:
        q1 = []
        q2 = []
        for i in range(len(x)):
            print(f"Для {i+1} точки")
            q1.append(math.atan2(-x[i], y[i]))
            print(f"q1 = {math.degrees(q1[i])}°")
            q2.append(((y[i])**2+(x[i])**2)**(1/2) - a1)
            print(f"q2 = {q2[i]} cm")
            print(f"(При x = {x[i]}, y = {y[i]})")
            print("=====================")
        return q1, q2

def robot_cylinder_velocity(chosen_t=2, a1=50,
                            q1=[73.61045966596522, 73.61045966596522, -3.21548399174821, -79.01934998982645],
                            q2=[-14.559909706661301, -14.559909706661301, 39.140338792266206, 18.249542123006222],
                            q1_velocity=[], q2_velocity=[],
                            x=[-34, 5, 67], y=[10, 89, 13], x_velocity=[], y_velocity=[]):
    a1 = abs(a1)
    if chosen_t == 1:
        y_velocity = []
        x_velocity = []
        for i in range(len(q1)):
            print(f"Для {i + 1} конфигурации")
            q1_velocity_rad = math.radians(q1_velocity[i])
            q1_rad = math.radians(q1[i])
            y_velocity.append(-(a1 + q2[i]) * math.sin(q1_rad) * q1_velocity_rad + math.cos(q1_rad) * q2_velocity[i])
            x_velocity.append(-(a1 + q2[i]) * math.cos(q1_rad) * q1_velocity_rad - math.sin(q1_rad) * q2_velocity[i])
            print(f"x_velocity = {x_velocity[i]}")
            print(f"y_velocity = {y_velocity[i]}")
            print(f"(При q1 = {q1[i]}, q2 = {q2[i]}, q1_velocity = {q1_velocity[i]}, "
                  f"q2_velocity = {q2_velocity[i]}))")
            print("=====================")
        return x_velocity, y_velocity
    elif chosen_t == 2:
        q1_velocity = []
        q2_velocity = []
        for i in range(len(x)):
            print(f"Для {i + 1} точки")
            r2 = (x[i])**2 + (y[i])**2
            r = (r2)**(1/2)
            if r == 0:
                print(f"x = {x[i]}, y = {y[i]} - сингулярность (r = 0), решений нет")
                q1_velocity.append(None)
                q2_velocity.append(None)
                continue
            q1_velocity.append((x[i] * y_velocity[i] - y[i] * x_velocity[i]) / r2)
            print(f"q1_velocity = {math.degrees(q1_velocity[i])}°/s")
            q2_velocity.append((x[i] * x_velocity[i] + y[i] * y_velocity[i]) / r)
            print(f"q2_velocity = {q2_velocity[i]} cm/s")
            print(f"(При x = {x[i]}, y = {y[i]}, x_velocity = {x_velocity[i]}, y_velocity = {y_velocity[i]})")
            print("=====================")
        return q1_velocity, q2_velocity

def robot_cylinder_acceleration(chosen_t=2, a1=50,
                                q1=[73.61045966596522, 73.61045966596522, -3.21548399174821, -79.01934998982645],
                                q2=[-14.559909706661301, -14.559909706661301, 39.140338792266206, 18.249542123006222],
                                q1_velocity=[], q2_velocity=[], q1_acceleration=[], q2_acceleration=[],
                                x=[-34, 5, 67], y=[10, 89, 13], x_velocity=[], y_velocity=[], x_acceleration=[],
                                y_acceleration=[]):
    a1 = abs(a1)
    if chosen_t == 1:
        y_acceleration = []
        x_acceleration = []
        for i in range(len(q1)):
            print(f"Для {i + 1} конфигурации")
            q1_acceleration_rad = math.radians(q1_acceleration[i])
            q1_velocity_rad = math.radians(q1_velocity[i])
            q1_rad = math.radians(q1[i])
            y_acceleration.append(-(a1 + q2[i]) * (math.cos(q1_rad) * q1_velocity_rad**2 + math.sin(q1_rad)
                                  * q1_acceleration_rad) - 2 * math.sin(q1_rad) * q1_velocity_rad
                                  * q2_velocity[i] + math.cos(q1_rad) * q2_acceleration[i])
            x_acceleration.append((a1 + q2[i]) * (math.sin(q1_rad) * q1_velocity_rad**2 - math.cos(q1_rad) *
                                  q1_acceleration_rad) - 2 * math.cos(q1_rad) * q1_velocity_rad * q2_velocity[i] -
                                  math.sin(q1_rad) * q2_acceleration[i])
            print(f"x_acceleration = {x_acceleration[i]}")
            print(f"y_acceleration = {y_acceleration[i]}")
            print(f"(При q1 = {q1[i]}, q2 = {q2[i]}, q1_velocity = {q1_velocity[i]}, "
                  f"q2_velocity = {q2_velocity[i]}, q1_acceleration = {q1_acceleration[i]}, "
                  f"q2_acceleration = {q2_acceleration[i]}))")
            print("=====================")
        return x_acceleration, y_acceleration
    elif chosen_t == 2:
        q1_acceleration = []
        q2_acceleration = []
        for i in range(len(x)):
            print(f"Для {i + 1} точки")
            r2 = (x[i]) ** 2 + (y[i]) ** 2
            r = (r2) ** (1 / 2)
            if r == 0:
                print(f"x = {x[i]}, y = {y[i]} - сингулярность (r = 0), решений нет")
                q1_acceleration.append(None)
                q2_acceleration.append(None)
                continue
            q1_velocity = (x[i] * y_velocity[i] - y[i] * x_velocity[i]) / r2
            q2_velocity = (y[i] * y_velocity[i] + x[i] * x_velocity[i]) / r
            q1_acceleration.append((x[i] * y_acceleration[i] - y[i] * x_acceleration[i])/r2 - (2 * q1_velocity *
                                    q2_velocity) / r)
            print(f"q1_acceleration = {math.degrees(q1_acceleration[i])}°/s²")
            q2_acceleration.append((x[i] * x_acceleration[i] + y[i] * y_acceleration[i]) / r + r * q1_velocity**2)
            print(f"q2_acceleration = {q2_acceleration[i]} cm/s²")
            print(f"(При x = {x[i]}, y = {y[i]}, x_velocity = {x_velocity[i]}, y_velocity = {y_velocity[i]}, "
                  f"x_acceleration = {x_acceleration[i]}, y_acceleration = {y_acceleration[i]})")
            print("=====================")
        return q1_acceleration, q2_acceleration


def robot_coler(chosen_t=2, a2=50,
                q1=[73.61045966596522, 73.61045966596522, -3.21548399174821, -79.01934998982645],
                q2=[-14.559909706661301, -14.559909706661301, 39.140338792266206, 18.249542123006222],
                x=[-34, 5, 67], y=[10, 89, 13]):
    a2 = abs(a2)
    if chosen_t == 1:
        x = []
        y = []
        for i in range(len(q1)):
            print(f"Для {i + 1} конфигурации")
            q2_rad = math.radians(q2[i])
            y.append(q1[i] + a2 * math.cos(q2_rad))
            x.append(-a2 * math.sin(q2_rad))
            print(f"x = {x[i]}")
            print(f"y = {y[i]}")
            print(f"(При q1 = {q1[i]}, q2 = {q2[i]})")
            print("=====================")
        return x, y
    elif chosen_t == 2:
        q1 = []
        q2 = []
        q1_2 = []
        q2_2 = []
        for i in range(len(x)):
            print(f"Для {i+1} точки")
            if abs(x[i]) > a2:
                print(f"При x = {x[i]}, y = {y[i]} решений нет (длина звена a2 маленькая)")
                print(f"Ближайшее решение при a2 = x{i} = {x[i]} было бы:")
                q1.append(y[i])
                q1_2.append(y[i])
                print(f"q1 = {q1[i]} cm")
                q2.append(math.radians(-90))
                q2_2.append(math.radians(-90))
                print(f"q2 = {math.degrees(q2[i])}°")
                continue
            D = (a2 ** 2 - (x[i]) ** 2) ** (1 / 2)
            print("Первое решение:")
            q1.append(y[i] - D)
            print(f"q1 = {q1[i]} cm")
            q2.append(math.asin(-x[i]/a2))
            print(f"q2 = {math.degrees(q2[i])}°")

            print("Второе решение:")
            q1_2.append(y[i] + D)
            print(f"q1 = {q1_2[i]} cm")
            q2_2.append(math.radians(180 - math.degrees(math.asin(-x[i] / a2))))
            print(f"q2 = {math.degrees(q2_2[i])}°")
            print(f"(При x = {x[i]}, y = {y[i]})")
            print("=====================")
        return q1, q2, q1_2, q2_2

def robot_coler_velocity(chosen_t=2, a2=50,
                         q1=[73.61045966596522, 73.61045966596522, -3.21548399174821, -79.01934998982645],
                         q2=[-14.559909706661301, -14.559909706661301, 39.140338792266206, 18.249542123006222],
                         q1_velocity=[], q2_velocity=[],
                         x=[-34, 5, 67], y=[10, 89, 13], x_velocity=[], y_velocity=[]):
    a2 = abs(a2)
    if chosen_t == 1:
        x_velocity = []
        y_velocity = []
        for i in range(len(q1)):
            print(f"Для {i + 1} конфигурации")
            q2_rad = math.radians(q2[i])
            q2_velocity_rad = math.radians(q2_velocity[i])
            y_velocity.append(q1_velocity[i] - a2 * math.sin(q2_rad) * q2_velocity_rad)
            x_velocity.append(-a2 * math.cos(q2_rad) * q2_velocity_rad)
            print(f"x_velocity = {x_velocity[i]}")
            print(f"y_velocity = {y_velocity[i]}")
            print(f"(При q1 = {q1[i]}, q2 = {q2[i]}, q1_velocity = {q1_velocity[i]}, "
                  f"q2_velocity = {q2_velocity[i]}))")
            print("=====================")
        return x_velocity, y_velocity
    elif chosen_t == 2:
        q1_velocity = []
        q2_velocity = []
        q1_2_velocity = []
        q2_2_velocity = []
        for i in range(len(x)):
            print(f"Для {i+1} точки")
            if abs(x[i]) > a2:
                print(f"При x = {x[i]}, y = {y[i]} решений нет (длина звена a2 маленькая)")
                print(f"Ближайшее решение было бы, например, при a2 = x{i}+1 = {x[i] + 1}:")
                a2_fixed = abs(x[i]) + 1
                D = (a2_fixed ** 2 - (x[i]) ** 2) ** (1 / 2)
                print("Тогда первое решение было бы:")
                q1_velocity.append(y_velocity[i] + x[i] * x_velocity[i] / D)
                print(f"q1_velocity = {q1_velocity[i]} cm/s")
                q2_velocity.append(-x_velocity[i] / D)
                print(f"q2_velocity = {math.degrees(q2_velocity[i])}°/s")
                print("А второе решение было бы:")
                q1_2_velocity.append(y_velocity[i] - x[i] * x_velocity[i] / D)
                print(f"q1_velocity = {q1_2_velocity[i]} cm/s")
                q2_2_velocity.append(x_velocity[i] / D)
                print(f"q2_velocity = {math.degrees(q2_2_velocity[i])}°/s")
                print(
                    f"(При x = {x[i]}, y = {y[i]}, x_velocity = {x_velocity[i]}, y_velocity = {y_velocity[i]})")
                print("=====================")
                continue
            elif abs(x[i]) == a2:
                print(f"Точка сингулярности при x = {x[i]}, y = {y[i]}")
                print(f"Ближайшее решение было бы, например, при a2 = x{i}+1 = {x[i] + 1}:\n")
                a2_fixed = abs(x[i]) + 1
                D = (a2_fixed ** 2 - (x[i]) ** 2) ** (1 / 2)
                print("Тогда первое решение было бы:")
                q1_velocity.append(y_velocity[i] + x[i] * x_velocity[i] / D)
                print(f"q1_velocity = {q1_velocity[i]} cm/s")
                q2_velocity.append(-x_velocity[i] / D)
                print(f"q2_velocity = {math.degrees(q2_velocity[i])}°/s")
                print("А второе решение было бы:")
                q1_2_velocity.append(y_velocity[i] - x[i] * x_velocity[i] / D)
                print(f"q1_velocity = {q1_2_velocity[i]} cm/s")
                q2_2_velocity.append(x_velocity[i] / D)
                print(f"q2_velocity = {math.degrees(q2_2_velocity[i])}°/s")
                print(
                    f"(При x = {x[i]}, y = {y[i]}, x_velocity = {x_velocity[i]}, y_velocity = {y_velocity[i]})")
                print("=====================")
                continue
            D = (a2 ** 2 - (x[i]) ** 2) ** (1 / 2)
            print("Первое решение:")
            q1_velocity.append(y_velocity[i] + x[i] * x_velocity[i] / D)
            print(f"q1_velocity = {q1_velocity[i]} cm/s")
            q2_velocity.append(-x_velocity[i] / D)
            print(f"q2_velocity = {math.degrees(q2_velocity[i])}°/s")

            print("Второе решение:")
            q1_2_velocity.append(y_velocity[i] - x[i] * x_velocity[i] / D)
            print(f"q1_velocity = {q1_2_velocity[i]} cm/s")
            q2_2_velocity.append(x_velocity[i] / D)
            print(f"q2_velocity = {math.degrees(q2_2_velocity[i])}°/s")
            print(f"(При x = {x[i]}, y = {y[i]}, x_velocity = {x_velocity[i]}, y_velocity = {y_velocity[i]})")
            print("=====================")
        return q1_velocity, q2_velocity, q1_2_velocity, q2_2_velocity

def robot_coler_acceleration(chosen_t=2, a2=50,
                         q1=[73.61045966596522, 73.61045966596522, -3.21548399174821, -79.01934998982645],
                         q2=[-14.559909706661301, -14.559909706661301, 39.140338792266206, 18.249542123006222],
                         q1_velocity=[], q2_velocity=[], q1_acceleration=[], q2_acceleration=[],
                         x=[-34, 5, 67], y=[10, 89, 13], x_velocity=[], y_velocity=[], x_acceleration=[],
                         y_acceleration=[]):
    a2 = abs(a2)
    if chosen_t == 1:
        x_acceleration = []
        y_acceleration = []
        for i in range(len(q1)):
            print(f"Для {i + 1} конфигурации")
            q2_rad = math.radians(q2[i])
            q2_velocity_rad = math.radians(q2_velocity[i])
            q2_acceleration_rad = math.radians(q2_acceleration[i])
            y_acceleration.append(-a2 * math.cos(q2_rad) * q2_velocity_rad**2 + q1_acceleration[i] - a2 * math.sin(q2_rad)
                              * q2_acceleration_rad)
            x_acceleration.append(a2 * math.sin(q2_rad) * q2_velocity_rad**2 - a2 * math.cos(q2_rad)
                              * q2_acceleration_rad)
            print(f"x_acceleration = {x_acceleration[i]}")
            print(f"y_acceleration = {y_acceleration[i]}")
            print(f"(При q1 = {q1[i]}, q2 = {q2[i]}, q1_velocity = {q1_velocity[i]}, "
                  f"q2_velocity = {q2_velocity[i]}, q1_acceleration = {q1_acceleration[i]}, "
                  f"q2_acceleration = {q2_acceleration[i]}))")
            print("=====================")
        return x_acceleration, y_acceleration
    elif chosen_t == 2:
        q1_acceleration = []
        q2_acceleration = []
        q1_2_acceleration = []
        q2_2_acceleration = []
        for i in range(len(x)):
            print(f"Для {i+1} точки")
            if abs(x[i]) > a2:
                print(f"При x = {x[i]}, y = {y[i]} решений нет (длина звена a2 маленькая)")
                print(f"Ближайшее решение было бы, например, при a2 = x{i}+1 = {x[i] + 1}:")
                a2_fixed = abs(x[i]) + 1
                D = (a2_fixed ** 2 - (x[i]) ** 2) ** (1 / 2)
                D3 = D ** 3
                print("Тогда первое решение было бы:")
                q1_acceleration.append(y_acceleration[i] + ((x[i] * x_acceleration[i]) / D + (a2_fixed**2 * x_velocity[i]**2) / D3))
                print(f"q1_acceleration = {q1_acceleration[i]} cm/s²")
                q2_acceleration.append(-((x_acceleration[i]) / D + (x[i] * x_velocity[i]**2) / D3))
                print(f"q2_acceleration = {math.degrees(q2_acceleration[i])}°/s²")
                print("А второе решение было бы:")
                q1_2_acceleration.append(y_acceleration[i] - ((x[i] * x_acceleration[i]) / D + (a2_fixed**2 * x_velocity[i]**2) / D3))
                print(f"q1_acceleration = {q1_2_acceleration[i]} cm/s²")
                q2_2_acceleration.append((x_acceleration[i]) / D + (x[i] * x_velocity[i]**2) / D3)
                print(f"q2_acceleration = {math.degrees(q2_2_acceleration[i])}°/s²")
                print(
                    f"(При x = {x[i]}, y = {y[i]}, x_velocity = {x_velocity[i]}, y_velocity = {y_velocity[i]}), "
                    f"x_acceleration = {x_acceleration[i]}, y_acceleration = {y_acceleration[i]})")
                print("=====================")
                continue
            elif abs(x[i]) == a2:
                print(f"Точка сингулярности при x = {x[i]}, y = {y[i]}")
                print(f"Ближайшее решение было бы, например, при a2 = x{i}+1 = {x[i] + 1}:\n")
                a2_fixed = abs(x[i]) + 1
                D = (a2_fixed ** 2 - (x[i]) ** 2) ** (1 / 2)
                D3 = D ** 3
                print("Тогда первое решение было бы:")
                q1_acceleration.append(
                    y_acceleration[i] + ((x[i] * x_acceleration[i]) / D + (a2_fixed ** 2 * x_velocity[i] ** 2) / D3))
                print(f"q1_acceleration = {q1_acceleration[i]} cm/s²")
                q2_acceleration.append(-((x_acceleration[i]) / D + (x[i] * x_velocity[i] ** 2) / D3))
                print(f"q2_acceleration = {math.degrees(q2_acceleration[i])}°/s²")
                print("А второе решение было бы:")
                q1_2_acceleration.append(
                    y_acceleration[i] - ((x[i] * x_acceleration[i]) / D + (a2_fixed ** 2 * x_velocity[i] ** 2) / D3))
                print(f"q1_acceleration = {q1_2_acceleration[i]} cm/s²")
                q2_2_acceleration.append((x_acceleration[i]) / D + (x[i] * x_velocity[i] ** 2) / D3)
                print(f"q2_acceleration = {math.degrees(q2_2_acceleration[i])}°/s²")
                print(
                    f"(При x = {x[i]}, y = {y[i]}, x_velocity = {x_velocity[i]}, y_velocity = {y_velocity[i]}), "
                    f"x_acceleration = {x_acceleration[i]}, y_acceleration = {y_acceleration[i]})")
                print("=====================")
                continue
            D = (a2 ** 2 - (x[i]) ** 2) ** (1 / 2)
            D3 = D**3
            print("Первое решение:")
            q1_acceleration.append(y_acceleration[i] + ((x[i] * x_acceleration[i]) / D + (a2**2 * x_velocity[i]**2) / D3))
            print(f"q1_acceleration = {q1_acceleration[i]} cm/s²")
            q2_acceleration.append(-((x_acceleration[i]) / D + (x[i] * x_velocity[i]**2) / D3))
            print(f"q2_acceleration = {math.degrees(q2_acceleration[i])}°/s²")

            print("Второе решение:")
            q1_2_acceleration.append(y_acceleration[i] - ((x[i] * x_acceleration[i]) / D + (a2**2 * x_velocity[i]**2) / D3))
            print(f"q1_acceleration = {q1_2_acceleration[i]} cm/s²")
            q2_2_acceleration.append((x_acceleration[i]) / D + (x[i] * x_velocity[i]**2) / D3)
            print(f"q2_acceleration = {math.degrees(q2_2_acceleration[i])}°/s²")
            print(f"(При x = {x[i]}, y = {y[i]}, x_velocity = {x_velocity[i]}, y_velocity = {y_velocity[i]}, "
                  f"x_acceleration = {x_acceleration[i]}, y_acceleration = {y_acceleration[i]})")
            print("=====================")
        return q1_acceleration, q2_acceleration, q1_2_acceleration, q2_2_acceleration


mode = input("mode: ")
x = [-34, 5, 67]
y = [10, 89, 13]
q1 = [73.61045966596522, -3.21548399174821, -79.01934998982645]
q2 = [-14.559909706661301, 39.140338792266206, 18.249542123006222]
x_velocity = [1, 2, 3]
y_velocity = [4, 5, 6]
q1_velocity = [1, 2, 3]
q2_velocity = [4, 5, 6]
x_acceleration = [1, 2, 3]
y_acceleration = [4, 5, 6]
q1_acceleration = [1, 2, 3]
q2_acceleration = [4, 5, 6]
a1 = 50
a2 = 50
if mode == '3_points' or mode == None or mode == "" or mode == " " or mode == "2":
    robot_choose(x=x, y=y, x_velocity=x_velocity, y_velocity=y_velocity, x_acceleration=x_acceleration,
                 y_acceleration=y_acceleration, q1=q1, q2=q2, q1_velocity=q1_velocity, q2_velocity=q2_velocity,
                 q1_acceleration=q1_acceleration, q2_acceleration=q2_acceleration)
elif mode == "1" or mode == "skip":
    print("\n\n\nКоординаты")
    robot_cylinder(1, a1=a1, q1=q1, q2=q2, x=x, y=y)
    print("\n\n\nСкорости")
    robot_cylinder_velocity(1, a1=a1, q1=q1, q2=q2, q1_velocity=q1_velocity, q2_velocity=q2_velocity,
                            x=x, y=y, x_velocity=x_velocity, y_velocity=y_velocity)
    print("\n\n\nУскорения")
    robot_cylinder_acceleration(1, a1=a1, q1=q1, q2=q2, q1_velocity=q1_velocity, q2_velocity=q2_velocity,
                                q1_acceleration=q1_acceleration, q2_acceleration=q2_acceleration, x=x, y=y,
                                x_velocity=x_velocity, y_velocity=y_velocity, x_acceleration=x_acceleration,
                                y_acceleration=y_acceleration)
