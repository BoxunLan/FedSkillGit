"""FedSkillGit: federated skill evolution through versioned semantic commits."""

from __future__ import annotations

__version__ = "0.1.0"

from fedskillgit.config import RunConfig, load_config
from fedskillgit.datasets import Task
from fedskillgit.protocol import (
    Commit,
    Disposition,
    Edit,
    EditOperation,
    GlobalExperience,
    LocalExperience,
)
from fedskillgit.skill import SkillDocument

__all__ = [
    "Commit",
    "Disposition",
    "Edit",
    "EditOperation",
    "GlobalExperience",
    "LocalExperience",
    "RunConfig",
    "SkillDocument",
    "Task",
    "__version__",
    "load_config",
]
