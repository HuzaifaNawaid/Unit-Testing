import unittest
import sys
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


class CustomTestResult(unittest.TestResult):

    def __init__(self):
        super().__init__()
        self.records = []

    def addSuccess(self, test):
        super().addSuccess(test)
        self.records.append((test, "PASS"))

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.records.append((test, "FAIL"))

    def addError(self, test, err):
        super().addError(test, err)
        self.records.append((test, "ERROR"))

    def addSubTest(self, test, subtest, err):
        super().addSubTest(test, subtest, err)

        if err is None:
            status = "PASS"
        elif issubclass(err[0], test.failureException):
            status = "FAIL"
        else:
            status = "ERROR"

        self.records.append((subtest, status))


def run_tests(folder, title):

    suite = unittest.defaultTestLoader.discover(
        start_dir=folder,
        pattern="test_*.py"
    )

    result = CustomTestResult()
    suite.run(result)

    console.print()

    console.print(
        Panel(
            title,
            style="bold cyan",
            expand=False
        )
    )

    table = Table(
        title="Unit Testing Results",
        header_style="bold cyan",
        show_lines=True
    )

    table.add_column("Test ID", justify="center")
    table.add_column("Test Case")
    table.add_column("Status", justify="center")

    # Avoid counting a successful parent test twice
    # when it contains multiple subtests.
    parents = {
        test.test_case
        for test, status in result.records
        if hasattr(test, "test_case")
    }

    records = [
        (test, status)
        for test, status in result.records
        if test not in parents
    ]

    for index, (test, status) in enumerate(records, 1):

        if hasattr(test, "test_case"):
            name = f"Login Data Point {index}"
        else:
            name = test._testMethodName
            name = name.removeprefix("test_")
            name = name.replace("_", " ").title()

        color = "green" if status == "PASS" else "red"

        table.add_row(
            f"TC-{index:02d}",
            name,
            f"[bold {color}]{status}[/]"
        )

    console.print(table)

    total = len(records)
    passed = sum(s == "PASS" for _, s in records)
    failed = sum(s == "FAIL" for _, s in records)
    errors = sum(s == "ERROR" for _, s in records)

    rate = (passed / total * 100) if total else 0

    summary = Table(
        title="Test Execution Summary",
        show_header=False
    )

    summary.add_column("Metric")
    summary.add_column("Result", justify="right")

    summary.add_row("Total Test Cases", str(total))
    summary.add_row("Passed", f"[green]{passed}[/]")
    summary.add_row("Failed", f"[red]{failed}[/]")
    summary.add_row("Errors", f"[red]{errors}[/]")
    summary.add_row("Success Rate", f"{rate:.2f}%")

    console.print(summary)

    if total > 0 and result.wasSuccessful():
        console.print(
            "\n[bold green]"
            "ALL TEST CASES PASSED SUCCESSFULLY"
            "[/]"
        )
    else:
        console.print(
            "\n[bold red]TEST EXECUTION FAILED[/]"
        )

        for test, error in result.failures + result.errors:
            console.print(str(test), style="red")
            console.print(error, markup=False)

    return total > 0 and result.wasSuccessful()


if __name__ == "__main__":

    tasks = {
        "1": ("Task1", "STUDENT GRADE CALCULATOR"),
        "2": ("Task2", "LOGIN SYSTEM"),
        "3": ("Task3", "SHOPPING BILL CALCULATOR")
    }

    console.print(
        Panel(
            "LAB 09 - UNIT TESTING",
            style="bold cyan"
        )
    )

    console.print("1. Student Grade Calculator")
    console.print("2. Login System")
    console.print("3. Shopping Bill Calculator")

    choice = input("\nSelect Task (1/2/3): ")

    if choice in tasks:
        folder, title = tasks[choice]
        success = run_tests(folder, title)
        sys.exit(0 if success else 1)
    else:
        console.print("[red]Invalid task selection![/]")
        sys.exit(1)