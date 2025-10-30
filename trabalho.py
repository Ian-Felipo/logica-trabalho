import time
import random
import matplotlib.pyplot as plt

def measure_execution_time(algorithm, input):
    start_time = time.perf_counter()
    result = algorithm(input)
    end_time = time.perf_counter()
    execution_time = end_time - start_time
    return execution_time, result

def generate_sizes_input(number_sizes, minimum_size, maximum_size):
    if number_sizes <= 1: return [minimum_size]
    step = (maximum_size - minimum_size) / (number_sizes - 1)
    return [round(minimum_size + i * step) for i in range(number_sizes)]

def generate_random_wage(minimum_wage, maximum_wage): 
    return round(random.uniform(minimum_wage, maximum_wage), 2)

def generate_random_wages(number_wages, minimum_wage, maximum_wage):
    wages = [generate_random_wage(minimum_wage, maximum_wage) for _ in range(number_wages)]
    wages.sort()
    return wages
    
def generate_random_input(number_wages, minimum_wage, maximum_wage):
    return (generate_random_wages(number_wages, minimum_wage, maximum_wage), generate_random_wages(number_wages, minimum_wage, maximum_wage))

def generate_random_inputs(number_inputs, number_wages, minimum_wage, maximum_wage):
    return [generate_random_input(number_wages, minimum_wage, maximum_wage) for _ in range(number_inputs)]
    
def median_merge(arrays):
    array_1, array_2 = arrays
    array = array_1 + array_2
    array.sort()
    size = len(array)
    return (array[size//2 - 1] + array[size // 2]) / 2 if size % 2 == 0 else array[size//2]

def median_constant(array, start, end):
    size = end - start + 1
    middle = start + size // 2
    return (array[middle - 1] + array[middle]) / 2 if size % 2 == 0 else array[middle] 

def median_divide_conquer(arrays, array_1_start=0, array_1_end=None, array_2_start=0, array_2_end=None):
    array_1, array_2 = arrays  

    if array_1_end is None: array_1_end = len(array_1) - 1
    if array_2_end is None: array_2_end = len(array_2) - 1

    size = array_1_end - array_1_start + 1  

    if size == 1: return (array_1[array_1_start] + array_2[array_2_start]) / 2
    if size == 2: return (max(array_1[array_1_start], array_2[array_2_start]) + min(array_1[array_1_end], array_2[array_2_end])) / 2

    array_1_median = median_constant(array_1, array_1_start, array_1_end)
    array_2_median = median_constant(array_2, array_2_start, array_2_end)

    if array_1_median == array_2_median: return array_1_median

    array_1_middle = array_1_start + (size // 2)
    array_2_middle = array_2_start + (size // 2)

    if array_1_median < array_2_median:
        if size % 2 == 0:
            return median_divide_conquer(arrays, array_1_middle - 1, array_1_end, array_2_start, array_2_middle)
        else:
            return median_divide_conquer(arrays, array_1_middle, array_1_end, array_2_start, array_2_middle)
    else:
        if size % 2 == 0:
            return median_divide_conquer(arrays, array_1_start, array_1_middle, array_2_middle - 1, array_2_end)
        else:
            return median_divide_conquer(arrays, array_1_start, array_1_middle, array_2_middle, array_2_end)

def plot_graphics(x, y1, y2):
    plt.figure(figsize=(9,6))
    plt.plot(x, y1, 'o-', label='Juntar e ordenar (O(n log n))')
    plt.plot(x, y2, 'o-', label='Divisão e conquista (O(log n))')
    plt.xlabel("Tamanho de entrada")
    plt.ylabel("Tempo médio (s)")
    plt.title("Benchmark de mediana combinada")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("graph.png")

def benchmark(sizes_input, algorithm_measure_execution_time, algorithm_1, algorithm_2):
    average_execution_time_algorithm_1 = []
    average_execution_time_algorithm_2 = []
    
    for size_input in sizes_input:
        total_time_algorithm_1 = total_time_algorithm_2 = 0
        random_inputs = generate_random_inputs(10, size_input, 1000, 10000)
        for random_input in random_inputs:
            time_1, output_1 = algorithm_measure_execution_time(algorithm_1, random_input)
            total_time_algorithm_1 += time_1
            time_2, output_2 = algorithm_measure_execution_time(algorithm_2, random_input)
            total_time_algorithm_2 += time_2
            if (output_1 != output_2): raise Exception("Os outputs dos dois algoritmos estão diferentes.")
        media_time_1 = total_time_algorithm_1 / len(random_inputs)
        media_time_2 = total_time_algorithm_2 / len(random_inputs)
        average_execution_time_algorithm_1.append(media_time_1)
        average_execution_time_algorithm_2.append(media_time_2)
    plot_graphics(sizes_input, average_execution_time_algorithm_1, average_execution_time_algorithm_2)

sizes_input = generate_sizes_input(10**2, 10**2, 10**6)
benchmark(sizes_input, measure_execution_time, median_merge, median_divide_conquer)