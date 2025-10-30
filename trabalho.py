import time
import random
import matplotlib.pyplot as plt

def generate_sizes_input(number, floor, ceiling):
    if number <= 1:
        return [floor]
    step = (ceiling - floor) / (number - 1)
    return [round(floor + i * step) for i in range(number)]

def _generate_sizes_input(start, increment, number):
    return [start + i * increment for i in range(number)]

def generate_random_wage(floor, ceiling):
    return round(random.uniform(floor, ceiling), 2)

def generate_random_wages(number, floor, ceiling):
    wages = [generate_random_wage(floor, ceiling) for _ in range(number)]
    wages.sort()
    return wages

def generate_random_input(number, floor, ceiling):
    return (generate_random_wages(number, floor, ceiling), generate_random_wages(number, floor, ceiling))

def generate_random_inputs(size, number, floor, ceiling):
    return [generate_random_input(number, floor, ceiling) for _ in range(size)]

def print_input(input):
    wages_1, wages_2 = input
    print("\nVetor 1:")
    for wage in wages_1: print(wage)
    print("\nVetor 2:")
    for wage in wages_2: print(wage)

def plot_graphics(caminho, x, y1, y2):
    plt.plot(x, y1)
    plt.plot(x, y2)
    plt.xlabel("Input Size")
    plt.ylabel("Execution Time")
    plt.savefig("graph.png")
    
def median(input):
    wages_1, wages_2 = input
    wages = wages_1 + wages_2
    wages.sort()
    size = len(wages)
    if size % 2 != 0:
        return wages[size//2]
    else:
        return (wages[size//2 - 1] + wages[size // 2]) / 2 
    
def _median(wages):
    size = len(wages)
    if size % 2 != 0:
        return wages[size//2]
    else:
        return (wages[size//2 - 1] + wages[size // 2]) / 2

def median_optimised(input):
    A, B = input
    n = len(A)

    if n == 1:
        return (A[0] + B[0]) / 2
    if n == 2:
        return (max(A[0], B[0]) + min(A[1], B[1])) / 2

    def _median(wages):
        size = len(wages)
        if size % 2 != 0:
            return wages[size//2]
        else:
            return (wages[size//2 - 1] + wages[size // 2]) / 2

    mA = _median(A)
    mB = _median(B)

    if mA == mB:
        return mA

    mid = n // 2

    if mA < mB:
        if n % 2 == 0:
            return median_optimised((A[mid-1:], B[:mid+1]))
        else:
            return median_optimised((A[mid:], B[:mid+1]))
    else:
        if n % 2 == 0:
            return median_optimised((A[:mid+1], B[mid-1:]))
        else:
            return median_optimised((A[:mid+1], B[mid:]))


def medir_tempo():
    pass
        
def benchmark(algorithm_1, algorithm_2, sizes_input):
    medias_time_1 = []
    medias_time_2 = []
    for size_input in sizes_input:
        random_inputs = generate_random_inputs(10, size_input, 1000, 10000)
        time_total_1 = time_total_2 = 0
        for random_input in random_inputs:
            if (random_input[0] == None):
                print(str(random_inputs))
                print(str(random_input))
                raise Exception("random_input errado.")
            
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

def median_optimised_indices_tuple(input_pair, startA=0, endA=None, startB=0, endB=None):
    A, B = input_pair  # desempacota a tupla

    if endA is None:
        endA = len(A) - 1
    if endB is None:
        endB = len(B) - 1

    n = endA - startA + 1  # tamanho atual do subvetor

    # Casos base
    if n == 1:
        return (A[startA] + B[startB]) / 2
    if n == 2:
        return (max(A[startA], B[startB]) + min(A[endA], B[endB])) / 2

    # Função auxiliar para mediana de subvetor
    def _median_subarray(arr, lo, hi):
        size = hi - lo + 1
        mid = lo + size // 2
        if size % 2 == 0:
            return (arr[mid - 1] + arr[mid]) / 2
        else:
            return arr[mid]

    mA = _median_subarray(A, startA, endA)
    mB = _median_subarray(B, startB, endB)

    if mA == mB:
        return mA

    midA = startA + (n // 2)
    midB = startB + (n // 2)

    if mA < mB:
        if n % 2 == 0:
            return median_optimised_indices_tuple(input_pair, midA - 1, endA, startB, midB)
        else:
            return median_optimised_indices_tuple(input_pair, midA, endA, startB, midB)
    else:
        if n % 2 == 0:
            return median_optimised_indices_tuple(input_pair, startA, midA, midB - 1, endB)
        else:
            return median_optimised_indices_tuple(input_pair, startA, midA, midB, endB)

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

    
sizes_input = _generate_sizes_input(10, 50, 100)
#sizes_input = generate_sizes_input(100, 10, 1990)
benchmark(median, median_optimised_indices_tuple, sizes_input)
        
    
            
            
            
            
    