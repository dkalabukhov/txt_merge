from pathlib import Path


def read_file(file: Path) -> str:
    try:
        return file.read_text(encoding='utf-8')
    except UnicodeDecodeError:
        return file.read_text(encoding='cp1251')


def merge_files(data1: str, data2: str) -> str:
    return data1 + '\n' + data2


def write_file(merged_data: str, path: Path) -> None:
    path.write_text(merged_data, encoding='utf-8')
