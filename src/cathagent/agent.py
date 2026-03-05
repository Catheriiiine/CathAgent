from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from .config import AgentConfig, load_config
from .skills import NotesSkill, SkillContext, SkillRegistry


@dataclass
class Message:
    role: str
    content: str
    timestamp: datetime


class CathAgent:
    """Core agent class for your daily study life."""

    def __init__(self, config: AgentConfig | None = None) -> None:
        self.config = config or load_config()
        self.history: list[Message] = []
        self.skills = SkillRegistry()
        self._register_default_skills()

    def _register_default_skills(self) -> None:
        self.skills.register(NotesSkill())

    def handle(self, user_input: str) -> str:
        """Very simple placeholder agent logic."""
        now = datetime.utcnow()
        self.history.append(Message("user", user_input, now))

        ctx = SkillContext(storage_path=self.config.storage_path)
        skill_reply = self.skills.dispatch(user_input, ctx)
        if skill_reply is not None:
            reply = f"[skill] {skill_reply}"
        else:
            # TODO: plug in LLM, tools, etc.
            reply = f"[{self.config.name}] You said: {user_input}"

        self.history.append(Message("agent", reply, now))
        return reply

