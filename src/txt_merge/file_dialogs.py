import tkinter as tk
from pathlib import Path
from tkinter import filedialog


def select_file() -> Path | None:
    root = tk.Tk()
    root.withdraw()

    print("Открыт диалог выбора файла...")

    file_path = filedialog.askopenfilename(
        title="Выберите текстовый файл",
        filetypes=[("Текстовые файлы", "*.txt")]
    )

    root.destroy()

    return Path(file_path) if file_path else None


def select_filepath_to_save() -> Path | None:
    root = tk.Tk()
    root.withdraw()

    print("Октрыт диалог сохранения нового файла")

    file_path = filedialog.asksaveasfilename(
        title="Сохранить объединённый файл",
        defaultextension=".txt",
        filetypes=[("Текстовые файлы", "*.txt")],
        initialfile="result.txt"
    )

    root.destroy()

    return Path(file_path) if file_path else None