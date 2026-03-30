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
