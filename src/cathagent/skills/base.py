from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Protocol


@dataclass
class SkillContext:
    """Context passed to skills at call time."""

    storage_path: Path


class Skill(Protocol):
    """Interface all skills should implement."""

    name: str
    description: str

    def can_handle(self, user_input: str) -> bool:
        ...

    def run(self, user_input: str, ctx: SkillContext) -> str:
        ...


class SkillRegistry:
    """Simple in-memory registry of skills."""

    def __init__(self) -> None:
        self._skills: list[Skill] = []

    def register(self, skill: Skill) -> None:
        self._skills.append(skill)

    @property
    def skills(self) -> list[Skill]:
        return list(self._skills)

    def dispatch(self, user_input: str, ctx: SkillContext) -> str | None:
        """Return first skill response that can handle the input, or None."""
        for skill in self._skills:
            if skill.can_handle(user_input):
                return skill.run(user_input, ctx)
        return None

