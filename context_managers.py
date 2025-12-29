from typing import TextIO

class SafeFile:
    def __init__(self, filename: str, mode: str):
        self.filename = filename
        self.mode = mode
        self.file: TextIO | None = None

    def __enter__(self) -> TextIO:
        self.file = open(self.filename, self.mode, encoding="utf-8")
        return self.file

    def __exit__(self, exc_type, exc, tb):
        if self.file:
            self.file.close()
