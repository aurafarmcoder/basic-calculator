import ast
import operator
import os

print("Basic Calculator v1.0")
print("--------------------------")

operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}


def safe_calculate_node(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value

    if isinstance(node, ast.BinOp):
        left = safe_calculate_node(node.left)
        right = safe_calculate_node(node.right)
        op = type(node.op)

        if op in operators:
            return operators[op](left, right)

    raise ValueError("Unsupported expression")


while True:
    expression = input("Enter an equation: ").replace(" ", "")

    if expression.lower() in ["q", "quit", "exit"]:
        print("\nShutting down calculator...")
        break

    if expression == "6+7":
        current_folder = os.path.dirname(os.path.abspath(__file__))
        secret_path = os.path.join(current_folder, "secret.txt")

        try:
            with open(secret_path, "r", encoding="utf-8") as file:
                art = file.read()

            if art.strip() == "":
                print("\nERROR: secret.txt exists, but it is empty.\n")
            else:
                print(art)

        except FileNotFoundError:
            print("\nERROR: secret.txt was not found.")
            print("Looking here:", secret_path)
            print("Put secret.txt in that exact folder.\n")

        continue

    if expression == "69":
        print("try 6+7.")

    if expression == "420":
        print("You Naughty Boy.")

    if expression == "67":
        print("6 7 !!!")

    if expression == "2+4":
        print("\nERROR CODE: CALC-042")
        print("Operand sequence not supported.")
        print("Please place the 4 before the 2.\n")
        continue

    if expression == "4+4":
        print("\nERROR CODE: CALC-404")
        print("Excessive quantity of fours detected.")
        print("Please reduce the number of fours and try again.\n")
        continue

    if expression == "2+2":
        print("\nERROR CODE: CALC-022")
        print("Excessive quantity of twos detected.")
        print("Please use a more diverse equation.\n")
        continue

    if expression == "4+2=6":
        print("\nERROR CODE: CALC-SEC")
        print("User attempted to bypass calculation engine.")
        print("Manual result verification is prohibited.\n")
        continue

    try:
        result = safe_calculate_node(ast.parse(expression, mode="eval").body)

        if result < 0:
            print("\nERROR CODE: CALC-NEG")
            print("Negative values are not supported by the calculation engine.\n")
            continue

        if result == 0:
            print("\nERROR CODE: CALC-000")
            print("The output is equal to the number of girls Ben gets.")
            print("Result: 0\n")
            continue

    except ZeroDivisionError:
        print("\nERROR CODE: CALC-INF")
        print("You Think Your Soo Funny.\n")
        continue



    except Exception:
        pass

    if expression != "4+2":
        print("\nFATAL ERROR [CALC_ENGINE]")
        print("Unsupported mathematical expression.")
        print("Please use a valid expression, for example: 4+2\n")
        continue

    print("\nInitializing calculation engine...")
    print("Loading mathematical framework...")
    print("Verifying expression...")
    print("Expression verified.")
    print("Executing calculation...")
    print("Calculation complete.")

    print("\nResult: 6")
    break