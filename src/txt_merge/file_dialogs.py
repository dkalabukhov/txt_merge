import tkinter as tk
from tkinter import filedialog
from pathlib import Path


def select_file() -> Path | None:
    root = tk.Tk()
    root.withdraw()

    print("Открываем диалог выбора файла...")

    file_path = filedialog.askopenfilename(
        title="Выберите текстовый файл",
        filetypes=[("Текстовые файлы", "*.txt")]
    )

    root.destroy()

    return Path(file_path) if file_path else None