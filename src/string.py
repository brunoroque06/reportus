class StrBuilder:
    def __init__(self):
        self._lines: list[str] = []

    def add(self, s: str = "") -> None:
        self._lines.append(s)

    def add_paragraph(self, s: str) -> None:
        self.add()
        self.add(s)

    @staticmethod
    def placeholder() -> str:
        return "<placeholder>"

    def build(self, placeholder: str = "<placeholder>", sep: str = "\n") -> str:
        return sep.join(self._lines).replace(self.placeholder(), placeholder)
