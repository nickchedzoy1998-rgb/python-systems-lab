import subprocess
import sys

def test_cli_rejects_invalid_csv() -> None:
    # Execute CLI
    result = subprocess.run(
        [sys.executable, "-m", "python_systems_lab.guided_integrations.csv_cli.cli", "TestFiles/test_file.csv"],
        capture_output=True,
        text=True
    )

    assert result.stdout == ''
    assert result.stderr == 'Amount must be a valid decimal number\n'
    assert result.returncode == 1
    print(repr(result.stderr))

def test_cli_accepts_valid_csv():
    result = subprocess.run(
        [sys.executable, "-m", "python_systems_lab.guided_integrations.csv_cli.cli", "TestFiles/transactions.csv"], 
        capture_output=True,
        text=True
    )

    assert result.stdout == 'Successfully validated and loaded 3 rows.\n'
    assert result.stderr == ''
    assert result.returncode == 0

    print(f'STDOUT: {repr(result.stdout)}')
    print(f'STDERR{repr(result.stderr)}')
    print(f'RETURN CODE {repr(result.returncode)}')

if __name__ == "__main__":
    test_cli_accepts_valid_csv()
