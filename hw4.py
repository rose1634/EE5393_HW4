from itertools import product

# ============================================================
# Boolean helpers
# ============================================================

def OR(a, b):
    return 1 if (a or b) else 0

def AND(a, b):
    return 1 if (a and b) else 0

# ============================================================
# Six functions from the circuit
# ============================================================

def compute_functions(x1, x2, x3):
    f1 = AND(x1, OR(x2, x3))      # x1(x2 + x3)
    f2 = OR(x2, AND(x1, x3))      # x2 + x1x3
    f3 = AND(x3, OR(x1, x2))      # x3(x1 + x2)
    f4 = OR(x1, AND(x2, x3))      # x1 + x2x3
    f5 = AND(x2, OR(x1, x3))      # x2(x1 + x3)
    f6 = OR(x3, AND(x1, x2))      # x3 + x1x2

    return f1, f2, f3, f4, f5, f6

# ============================================================
# Optional check using the circuit recurrence itself
# ============================================================

def compute_from_feedback(x1, x2, x3):
    # Start with any guess for f6 and iterate.
    # The loop converges immediately for this circuit.
    f6 = 0
    for _ in range(5):
        f1 = AND(x1, f6)
        f2 = OR(x2, f1)
        f3 = AND(x3, f2)
        f4 = OR(x1, f3)
        f5 = AND(x2, f4)
        f6 = OR(x3, f5)
    return f1, f2, f3, f4, f5, f6

# ============================================================
# Print full truth table
# ============================================================

def print_truth_table():
    print("\nTruth table for the six circuit functions\n")
    print("-" * 78)
    print(f"{'(x1,x2,x3)':<12} {'f1':<4} {'f2':<4} {'f3':<4} {'f4':<4} {'f5':<4} {'f6':<4} {'check':<8}")
    print("-" * 78)

    all_ok = True

    for x1, x2, x3 in product([0, 1], repeat=3):
        direct = compute_functions(x1, x2, x3)
        feedback = compute_from_feedback(x1, x2, x3)

        ok = (direct == feedback)
        if not ok:
            all_ok = False

        status = "PASS" if ok else "FAIL"

        f1, f2, f3, f4, f5, f6 = direct
        print(f"{str((x1,x2,x3)):<12} {f1:<4} {f2:<4} {f3:<4} {f4:<4} {f5:<4} {f6:<4} {status:<8}")

    print("-" * 78)
    if all_ok:
        print("SUCCESS: all six functions agree with the circuit equations.")
    else:
        print("ERROR: at least one row did not match the circuit equations.")

# ============================================================
# Main
# ============================================================

if __name__ == "__main__":
    print_truth_table()