import csv


def controller_logic(reset, enable, input_a, input_b):

    inputs = [reset, enable, input_a, input_b]

    # Check missing inputs
    if any(value is None or value.strip() == "" for value in inputs):
        raise ValueError("Missing input detected")

    # Check binary inputs
    if any(value not in ("0", "1") for value in inputs):
        raise ValueError("Invalid input: only 0 or 1 is allowed")

    # Apply Boolean logic
    return int(
        reset == "0"
        and enable == "1"
        and input_a == "1"
        and input_b == "1"
    )


# PART 1: Validate all 16 practice records

results = []

with open("input/practice-data.csv", "r", newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:

        expected = int(row["expected_output"])

        observed = controller_logic(
            row["reset"],
            row["enable"],
            row["input_a"],
            row["input_b"]
        )

        status = "PASS" if expected == observed else "FAIL"

        results.append({
            "case_id": row["case_id"],
            "expected": expected,
            "observed": observed,
            "pass_fail": status
        })


# Save the 16-record results

with open("output/03_Validation_Results.csv", "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["case_id", "expected", "observed", "pass_fail"]
    )

    writer.writeheader()
    writer.writerows(results)


# PART 2: Run three special validation tests

special_tests = []


def run_special_test(test_id, test_name, expected, test_inputs):

    try:
        observed = controller_logic(*test_inputs)
        actual = f"Output {observed}"

    except ValueError as error:
        actual = str(error)

    status = "PASS" if actual == expected else "FAIL"

    special_tests.append({
        "test_id": test_id,
        "test_case": test_name,
        "expected": expected,
        "observed": actual,
        "pass_fail": status
    })

    print(test_id, "|", test_name, "|", actual, "|", status)


print("\nSPECIAL VALIDATION TESTS")
print("-" * 50)

run_special_test(
    "T01", "Normal input",
    "Output 1", ("0", "1", "1", "1")
)

run_special_test(
    "T02", "Missing input",
    "Missing input detected", ("0", "1", "", "1")
)

run_special_test(
    "T03", "Invalid input",
    "Invalid input: only 0 or 1 is allowed", ("2", "1", "1", "1")
)


# Save special test results

with open("output/04_Special_Test_Results.csv", "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["test_id", "test_case", "expected", "observed", "pass_fail"]
    )

    writer.writeheader()
    writer.writerows(special_tests)


# Final summary

passed = sum(row["pass_fail"] == "PASS" for row in results)
special_passed = sum(row["pass_fail"] == "PASS" for row in special_tests)

print("\nFINAL VALIDATION SUMMARY")
print("Dataset cases:", len(results))
print("Dataset passed:", passed)
print("Special tests:", len(special_tests))
print("Special tests passed:", special_passed)
