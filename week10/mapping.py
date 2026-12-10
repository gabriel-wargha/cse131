
import functools


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

def map_data(process_function, data):
    mapped_data = []

    for item in data:
        mapped_data.append(process_function(item))
    return mapped_data

def reduce_data(process_function, data, initial):
    result = initial

    for item in data:
        result = process_function(result, item)
    return result


def main():
    fahrenheit_temperatures = [-40, 0, 32, 100, 212]
    celsius_temperatures = map_data(fahrenheit_to_celsius, fahrenheit_temperatures)

    print(celsius_temperatures)
    
    numbers = range(100)
    
    odd_numbers = list(filter(lambda n : n%2, numbers ))
    print(odd_numbers)
    
    even_numbers = list(filter(lambda n : not n%2, numbers ))
    print(even_numbers)
    

    total = functools.reduce(lambda a, b: a + b, numbers)
    print(total)

    my_total = reduce_data(lambda a, b: a * b, numbers, 0)
    print(my_total)

if __name__ == "__main__":
    main()
