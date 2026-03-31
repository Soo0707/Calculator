from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsRegressor
from sklearn.model_selection import GridSearchCV

import numpy as np

SAMPLES = 200000
LOWER_INT_LIMIT = -32768
UPPER_INT_LIMIT = 32767
TRAIN_SPLIT = 0.2

def main():
    evidence, labels = generate_data()

    train_evidence, test_evidence, train_labels, test_labels = train_test_split(
            evidence, labels, test_size = TRAIN_SPLIT
            )

    pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('classifier', KNeighborsRegressor())
        ])

    parameter_grid = {
                'classifier__n_neighbors': [i for i in range(1, 11)],
                'classifier__weights': ['uniform', 'distance']
            }

    model = GridSearchCV(pipeline, parameter_grid, cv = 3)
    model.fit(train_evidence, train_labels)

    print(f"Best K: {model.best_params_['classifier__n_neighbors']}")
    print(f"Best Weight: {model.best_params_['classifier__weights']}")
    print(f"Best Score: {model.best_score_}")
    
    predictions = model.predict(test_evidence)

    correct_count = 0
    for prediction, label in zip(predictions, test_labels):
        if prediction == label:
            correct_count += 1

    print(f"Vibes (Accuracy): {correct_count / predictions.size}")
'''

    while True:
        a = int(input("a? "))
        b = int(input("b? "))
        op = operator_to_int(input("operator? "))

        prediction = pipeline.predict(np.array([a, b, op], dtype = int).reshape(1, -1))

        print(prediction[0])
        '''

def generate_data():
    rng = np.random.default_rng()
    a_list = rng.integers(low = LOWER_INT_LIMIT, high = UPPER_INT_LIMIT, size = SAMPLES)
    b_list = rng.integers(low = 1, high = UPPER_INT_LIMIT + 1, size = SAMPLES) # non-inclusive max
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
