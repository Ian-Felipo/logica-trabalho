import time
import random
import matplotlib.pyplot as plt

def measure_execution_time(algorithm, *args):
    start_time = time.perf_counter()
    result = algorithm(args)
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
    return [generate_random_wage(minimum_wage, maximum_wage) for _ in range(number_wages)]
    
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

def median_constant(array, lo, hi):
    size = hi - lo + 1
    mid = lo + size // 2
    if size % 2 == 0: return (array[mid - 1] + array[mid]) / 2
    else: return array[mid]

def median_divide_conquer(arrays, array_1_start=0, array_1_end=None, array_2_start=0, array_2_end=None):
    array_1, array_2 = arrays  

    if endA is None:
        endA = len(A) - 1
    if endB is None:
        endB = len(B) - 1

    n = endA - startA + 1  

    if n == 1:
        return (A[startA] + B[startB]) / 2
    if n == 2:
        return (max(A[startA], B[startB]) + min(A[endA], B[endB])) / 2

    mA = median(A, startA, endA)
    mB = median(B, startB, endB)

    if mA == mB:
        return mA

    midA = startA + (n // 2)
    midB = startB + (n // 2)

    if mA < mB:
        if n % 2 == 0:
            return median_divide_conquer(input_pair, midA - 1, endA, startB, midB)
        else:
            return median_divide_conquer(input_pair, midA, endA, startB, midB)
    else:
        if n % 2 == 0:
            return median_divide_conquer(input_pair, startA, midA, midB - 1, endB)
        else:
            return median_divide_conquer(input_pair, startA, midA, midB, endB)

def benchmark(sizes_input, algorithm_1, algorithm_2):
    average_execution_time_algorithm_1 = average_execution_time_algorithm_2 = []
    
    for size_input in sizes_input:
        total_time_algorithm_1 = total_time_algorithm_2 = 0
        random_inputs = generate_random_inputs(10, size_input, 1000, 10000)
        for random_input in random_inputs:
            start = time.perf_counter()
            output_1 = algorithm_1(random_input)
            end = time.perf_counter()
            time_1 = end - start
            time_total_1 += time_1

            start = time.perf_counter()
            output_2 = algorithm_2(random_input)
            end = time.perf_counter()
            time_2 = end - start
            time_total_2 += time_2

            if (output_1 != output_2): raise Exception("Os outputs dos dois algoritmos estão diferentes.")

        media_time_1 = time_total_1 / len(random_inputs)
        media_time_2 = time_total_2 / len(random_inputs)
        medias_time_1.append(media_time_1)
        medias_time_2.append(media_time_2)
    _plot_graphics(sizes_input, medias_time_1, medias_time_2)

def _plot_graphics(x, y1, y2):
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

    
sizes_input = generate_sizes_input(10**2, 10**2, 10**4)
benchmark(median, median_divide_conquer, sizes_input)

##################################

def print_input(input):
    wages_1, wages_2 = input
    print("\nVetor 1:")
    for wage in wages_1: print(wage)
    print("\nVetor 2:")
    for wage in wages_2: print(wage)
            
            
            
    