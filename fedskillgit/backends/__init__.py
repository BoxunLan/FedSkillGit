"""Model backends used by real FedSkillGit experiments."""

from fedskillgit.backends.base import CallableBackend, ChatMessage, ModelBackend
from fedskillgit.backends.factory import build_backend
from fedskillgit.backends.openai_compatible import OpenAICompatibleBackend

__all__ = [
    "CallableBackend",
    "ChatMessage",
    "ModelBackend",
    "OpenAICompatibleBackend",
    "build_backend",
]
