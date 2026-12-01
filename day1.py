from collections import Counter
import math

example_data = 'day1problem1Test.txt'
data = 'day1problem1.txt'

def open_file_and_return_numbers(file_path: str) -> list:
    results = []
    with open(file_path, 'r') as file:
        for line in file:
            number = int(line)
            results.append(number)
    return results

def count_of_all_numbers(numbers: list) -> list:
    counts = Counter(numbers)
    return counts.most_common()

def top_three(counts: list)-> list:
    numbers = [number[0] for number in counts]
    top_3 = numbers[:3]
    return top_3

def bottom_three(counts: list) -> list:
    numbers = [number[0] for number in counts]
    bottom_three = numbers[:-4:-1]
    return bottom_three

def product(numbers: list) -> int:
    return math.prod(numbers)

example = open_file_and_return_numbers(example_data)
example_counts = count_of_all_numbers(example)
example_top_three = top_three(example_counts)
example_bottom_three = bottom_three(example_counts)
exaple_top_three_product = product(example_top_three)
example_bottom_three_product = product(example_bottom_three)

print(f"example top three {example_bottom_three_product}"
      f", bottom three {example_bottom_three_product}")

data_results = open_file_and_return_numbers(data)
data_counts = count_of_all_numbers(data_results)
data_top_three = top_three(data_counts)
data_bottom_three = bottom_three(data_counts)
data_top_three_product = product(data_top_three)
data_bottom_three_product = product(data_bottom_three)

print(f"actual top three {data_top_three_product}"
      f", actual three {data_bottom_three_product}")