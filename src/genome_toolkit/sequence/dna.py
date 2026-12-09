""" DNA specific seq validation """

from pydantic import field_validator

from .base import Sequence

DNA_ALPHABET = frozenset("ACGTN")

class DNA(Sequence):
    """ DNA seq validated against the A, C, G, T, and N alphabet"""

    @field_validator("sequence")
    @classmethod
    def validate_nucleotides(cls, value: str) -> str:
        """Normalize DNA to uppercase and reject unsupported"""
        normalized = value.upper()
        invalid = set(normalized) - DNA_ALPHABET

        if invalid :
            symbols =", ".join(sorted(invalid))
            raise ValueError(
                f"Seq has invalid DNA {symbols}"
            )
        
        return normalized