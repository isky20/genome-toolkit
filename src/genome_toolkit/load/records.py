""" Lightweight records returned by seq loaders """

from dataclasses import dataclass

@dataclass(frozen=True , slots=True)
class SequenceRecord:
    """Parsed seq data before biological validation"""

    identifier: str
    sequence: str
    description: str | None=None