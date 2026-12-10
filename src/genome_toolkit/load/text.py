"""Loader for plain-text seq files."""


from pathlib import Path # collect it whatever os

from .records import SequenceRecord


def get_sequence(filepath: str | Path) -> SequenceRecord:
    """Load one seq and remove all whitespace
    
    Args:
        filepath: Path to a plain-text file containing a seq.

    Returns: 
        A neutral seq record containing the parsed seq.

    Raises:
        ValueeRROR: if the file contains no seq
         
    """
    path = Path(filepath)

    with path.open("r", encoding="utf-8") as file:
        sequence = "".join("".join(line.split()) for line in file)

        if not sequence:
            raise ValueError(f"'{path}' does not have seq data.")

    return SequenceRecord(
        identifier = path.stem,  #use the name of file as id
        sequence = sequence,
    )