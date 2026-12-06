from txt_merge.file_dialogs import select_file
from pathlib import Path


def validate_filepath(filepath: Path | None) -> bool:
    return filepath is not None and filepath.exists()


def main():
    file_path1 = select_file()
    if not validate_filepath(file_path1):
        print('Файл не выбран. Завершаю программу')
        return

    file_path2 = select_file()
    if not validate_filepath(file_path2):
        print('Файл не выбран. Завершаю программу')
        return

    if file_path1 == file_path2:
        print('Вы выбрали один и тот же файл. Завершаю программу')
        return

if __name__ == '__main__':
    main()
