from pathlib import Path

from txt_merge.file_dialogs import select_file, select_filepath_to_save
from txt_merge.file_manager import merge_files, read_file, write_file


def validate_filepath(filepath: Path | None) -> bool:
    return filepath is not None and filepath.exists()


def main():
    file_path1 = select_file()
    if not validate_filepath(file_path1):
        print('Файл не выбран. Программа завершена')
        return

    file_path2 = select_file()
    if not validate_filepath(file_path2):
        print('Файл не выбран. Программа завершена')
        return

    if file_path1 == file_path2:
        print('Вы выбрали один и тот же файл. Программа завершена')
        return

    if file_path1 is not None:
        file1 = read_file(file_path1)

    if file_path2 is not None:
        file2 = read_file(file_path2)

    data = merge_files(file1, file2)

    file_path_to_save = select_filepath_to_save()

    if file_path_to_save is None:
        print('Отмена сохранения файла. Программа завершена')

    if file_path_to_save is not None:
        write_file(data, file_path_to_save)

    print(f'Объединенный файл сохранен в: {file_path_to_save}')
    input('Нажмите enter для выхода из программы...')


if __name__ == '__main__':
    main()
