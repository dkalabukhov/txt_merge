# txt_merge

Простая Python-программа для объединения двух текстовых файлов в один.

## Возможности

- Выбор двух файлов `.txt` через диалоговые окна.
- Поддержка кодировок UTF-8 и CP1251.
- Объединение содержимого файлов.
- Сохранение результата в новый файл.

## Требования

- Python 3.15+
- [uv](https://docs.astral.sh/uv/)

## Установка

```bash
git clone https://github.com/dkalabukhov/txt_merge.git
cd txt_merge
uv sync
```

## Запуск

```bash
make run
```

## Тестирование

```bash
make test
```
