import subprocess
import sys
from pathlib import Path

def find_project_root(start_directory: Path) -> Path:
    candidates = list(start_directory.parents)
    candidates.insert(0, start_directory)

    for cand_dir in candidates:
        pyproject_path = cand_dir / "pyproject.toml"
        if pyproject_path.is_file():
            return cand_dir
            
    raise FileNotFoundError('Could not find file pyproject.toml')


def test_cli_rejects_invalid_csv() -> None:
    root = find_project_root(Path(__file__).resolve().parent)

    # Execute CLI
    result = subprocess.run(
        [sys.executable, "-m", "python_systems_lab.guided_integrations.csv_cli.cli", "TestFiles/test_file.csv"],
        capture_output=True,
        text=True,
        cwd=root
    )

    assert result.stdout == ''
    assert result.stderr == 'Amount must be a valid decimal number\n'
    assert result.returncode == 1

def test_cli_accepts_valid_csv() -> None:
    root = find_project_root(Path(__file__).resolve().parent)

    result = subprocess.run(
        [sys.executable, "-m", "python_systems_lab.guided_integrations.csv_cli.cli", "TestFiles/transactions.csv"], 
        capture_output=True,
        text=True,
        cwd=root
    )

    assert result.stdout == 'Successfully validated and loaded 3 rows.\n'
    assert result.stderr == ''
    assert result.returncode == 0

def test_cli_rejects_missing_file_argument() -> None:
    root = find_project_root(Path(__file__).resolve().parent)

    result = subprocess.run(
        [sys.executable, "-m", "python_systems_lab.guided_integrations.csv_cli.cli"], 
        capture_output=True,
        text=True,
        cwd=root
    )

    assert result.stdout == ''
    assert "the following arguments are required: file_path" in result.stderr 
    assert result.returncode == 2
