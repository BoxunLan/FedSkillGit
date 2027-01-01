"""Public exception hierarchy for FedSkillGit."""

from __future__ import annotations


class FedSkillGitError(Exception):
    """Base class for expected FedSkillGit failures."""


class ConfigurationError(FedSkillGitError):
    """The run configuration is invalid or unavailable."""


class ProtocolError(FedSkillGitError):
    """A protocol record or state transition is invalid."""


class WorkspaceError(FedSkillGitError):
    """A run directory or artifact is unsafe or inconsistent."""


class PrivacyError(FedSkillGitError):
    """A commit failed the privacy filter."""


class ModelError(FedSkillGitError):
    """A model backend returned an invalid or failed response."""


class StateError(FedSkillGitError):
    """A checkpoint is corrupt or incompatible with the active run."""
