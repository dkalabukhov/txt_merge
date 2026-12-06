# TXT Merge

A simple Python application for merging two text files into one.

The application uses graphical file dialogs to let you select the input files and choose where to save the result.

## Features

- Select two `.txt` files using file dialogs.
- Read files encoded in UTF-8 or CP1251.
- Merge the contents of both files in the order they were selected.
- Save the result as a new `.txt` file.
- Prevent selecting the same file twice.

## Requirements

- Python 3.15 or later
- [uv](https://docs.astral.sh/uv/)

## Installation

Clone the repository:

```bash
git clone https://github.com/dkalabukhov/txt_merge.git
cd txt_merge
```

Install project dependencies:

```bash
uv sync
```

## Usage

Install dependencies:

```bash
make install
```

Run the application:

```bash
make run
```

Alternatively, use:

```bash
uv run python -m txt_merge.main
```

Follow the file dialogs:

1. Select the first text file.
2. Select the second text file.
3. Choose the destination and name for the merged file.
4. The application will save the combined text.

The contents of the second file are appended after the contents of the first file, separated by a newline.

## Windows Executable

A Windows executable is built automatically using GitHub Actions.

To download it:

1. Open the repository's **Actions** tab.
2. Select the latest **Build Windows executable** workflow run.
3. Download the `txt-merge-windows` artifact.
4. Extract the archive and run `txt-merge.exe`.

You can also start a build manually using the **Run workflow** button.

## Development

Run tests:

```bash
make test
```

Check code style:

```bash
make lint
```

Automatically fix supported lint issues:

```bash
make lint-fix
```