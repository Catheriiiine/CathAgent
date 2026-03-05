from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .base import Skill, SkillContext


@dataclass
class NotesSkill:
    """Very simple text-file based notes skill.

    Usage examples:
    - /note add review chapter 3
    - /note list
    """

    name: str = "notes"
    description: str = "Keep very simple study notes in a local file."
    filename: str = "notes.txt"

    def _file(self, ctx: SkillContext) -> Path:
        return ctx.storage_path / self.filename

    def can_handle(self, user_input: str) -> bool:
        return user_input.strip().startswith("/note")

    def run(self, user_input: str, ctx: SkillContext) -> str:
        parts = user_input.strip().split(maxsplit=2)
        if len(parts) == 1 or parts[1] in {"help", "?"}:
            return "Usage: /note add <text> | /note list"

        command = parts[1]
        if command == "add" and len(parts) == 3:
            text = parts[2]
            file = self._file(ctx)
            file.parent.mkdir(parents=True, exist_ok=True)
            with file.open("a", encoding="utf-8") as f:
                f.write(text + "\n")
            return f"Added note: {text}"

        if command == "list":
            file = self._file(ctx)
            if not file.exists():
                return "No notes yet."
            content = file.read_text(encoding="utf-8").strip()
            return content or "No notes yet."

        return "Unknown /note command. Try: /note add <text> or /note list."

