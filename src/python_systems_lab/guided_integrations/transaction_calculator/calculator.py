from pathlib import Path

def csv_exists(file_location: str | Path) -> Path:
    file_path = Path(file_location)

    if not file_path.suffix:
        file_path = file_path + '.csv'

    if file_path.is_file():
        return file_path

    raise FileNotFoundError(f'Unable to locate file in location {file_location}')

def read_csv()



