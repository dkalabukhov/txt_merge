from pathlib import Path

from txt_merge.file_manager import merge_files, read_file, write_file


def test_read_file_utf8(tmp_path: Path) -> None:
    file_path = tmp_path / 'utf8.txt'
    file_path.write_text('Кто успел, тот и съел!')

    actual = read_file(file_path)
    expected = 'Кто успел, тот и съел!'

    assert actual == expected


def test_read_file_cp1251(tmp_path: Path) -> None:
    file_path = tmp_path / 'cp1251.txt'
    file_path.write_bytes("Привет, мир!".encode("cp1251"))

    actual = read_file(file_path)
    excpected = 'Привет, мир!'

    assert actual == excpected


def test_read_and_merge_files(tmp_path: Path) -> None:
    file_path1 = tmp_path / 'first.txt'
    file_path2 = tmp_path / 'second.txt'

    file_path1.write_text("Так кричит фазан,")
    file_path2.write_text("Будто это он открыл\nПервую звезду.")

    file1 = read_file(file_path1)
    file2 = read_file(file_path2)

    actual = merge_files(file1, file2)
    expected = "Так кричит фазан,\nБудто это он открыл\nПервую звезду."

    assert actual == expected


def test_write_file(tmp_path: Path) -> None:
    file_path = tmp_path / 'new_file.txt'

    write_file('Результат объединения', file_path)

    assert file_path.exists()
    assert file_path.read_text(encoding="utf-8") == "Результат объединения"
