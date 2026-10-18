import time


def speed_calc_decorator(func):
    def wrapper_function():
        start_time = time.time()
        func()
        end_time = time.time()
        final_time = end_time - start_time
        print(f"{func.__name__} lasted {round(final_time,2)} seconds")

    return wrapper_function


@speed_calc_decorator
def fast_function():
    f = 0
    for i in range(100000):
        f += i * i


@speed_calc_decorator
def slow_function():
    f = 0
    for i in range(10000000):
        f += i * i

fast_function()
slow_function()