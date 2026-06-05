from dataclasses import dataclass
from typing import Optional
import random
import string


@dataclass
class Note:
    title: str
    content: str
    id: Optional[int] = None

    def to_dict(self) -> dict:
        return {"title": self.title, "content": self.content}


class NoteFactory:

    @staticmethod
    def valid_note(title: str, content: str) -> Note:
        return Note(title=title, content=content)

    @staticmethod
    def invalid_note_empty_title(content: str) -> Note:
        return Note(title="", content=content)

    @staticmethod
    def invalid_note_empty_content(title: str) -> Note:
        return Note(title=title, content="")

    @staticmethod
    def invalid_note_empty() -> Note:
        return Note(title="", content="")

    @staticmethod
    def random_note(title_length: int = 10, content_length: int = 50) -> Note:
        title = ''.join(random.choices(string.ascii_letters + string.digits, k=title_length))
        content = ''.join(random.choices(string.ascii_letters + string.digits + ' ', k=content_length))
        return Note(title=title, content=content)