from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

import numpy as np

SAMPLES = 10000
LOWER_INT_LIMIT = -32768
UPPER_INT_LIMIT = 32767 + 1 # non-inclusive

def main():
    evidence, labels = generate_data()

    model = KNeighborsClassifier(n_neighbors = 1)

def generate_data():
    rng = np.random.default_rng()
    a_list = rng.integers(low = LOWER_INT_LIMIT, high = UPPER_INT_LIMIT, size = SAMPLES)
    b_list = rng.integers(low = LOWER_INT_LIMIT, high = UPPER_INT_LIMIT, size = SAMPLES)
    op_list = rng.integers(low = 0, high = 4, size = SAMPLES)

    evidence = []
    labels = []

    for a, b, op in zip(a_list, b_list, op_list):
        evidence.append(np.array([a, b, op], dtype = int))
        labels.append(evaluate_result(a, b, op))

    return evidence, labels

def operator_to_int(op):
    match op:
        case "+":
            return 0
        case "-":
            return 1
        case "*":
            return 2
        case "/":
            return 3

def evaluate_result(a, b, op):
    match op:
        case 0:
            res = a + b
        case 1:
            res = a - b
        case 2:
            res = a * b
        case 3:
            res = a // b
    
    return int(res)

if __name__ == "__main__":
	main()
