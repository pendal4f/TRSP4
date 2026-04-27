from __future__ import annotations


class CustomExceptionA(Exception):
    def __init__(self, detail: str = "CustomExceptionA happened"):
        self.detail = detail


class CustomExceptionB(Exception):
    def __init__(self, detail: str = "CustomExceptionB happened"):
        self.detail = detail

