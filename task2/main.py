import random
import scipy.integrate as spi

def f(x):
    return x**2

def monte_carlo_integral(f, a, b, n = 1000000):
    f_max = f(b)
    counter_under_curve = 0

    for i in range(n):
        x = random.uniform(a, b)
        y = random.uniform(0, f_max)

        if y <= f(x):
            counter_under_curve += 1
        
    rectangle_area = (b - a) * f_max
    integral = counter_under_curve * (rectangle_area / n)

    return integral

a = 0
b = 2

print(f"Значення інтеграламетодом Монте-Карло: {monte_carlo_integral(f, a, b)}")


# Перевірка обчислення інтеграла 

result, error = spi.quad(f, a, b)

print("Перевірка значення інтеграл через функцію quad: ", result, error)