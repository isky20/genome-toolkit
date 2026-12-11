# fasta loader

from .records import SequenceRecord
from pathlib import Path

def _parse_header(line: str) -> tuple[str, str | None]:
    """Split one fa header into id and op desc.

    Args:
        line: Fa header line beginning with `>`.

    Returns:
        The seq identifier and opt description

    Raises:
        ValueError: If the Fa header does not contain an id.
    
    """

    header = line[1:].strip() # reove >

    if not header:
        raise ValueError(" A fa header must have id.")

    
    # split id and desc

    parts = header.split(maxsplit=1)

    identifier = parts[0]
    description = parts[1] if len(parts) == 2 else None

    return identifier, description



def get_headers(
    filepath:str | Path,
) -> list[tuple[str,str| None]]:

    """" Return FASTA identifiers and description in file order.

    Args:
        filepath: Path to the fasta file.

    Returns:
        identifiers and opt description tuples in file order.

    Raises:
        ValueError: if sequence data appears before the first header,
        or the file contains no Fa records.
    """
    # coverts the supplied filepath into a Path
    path = Path(filepath)

    headers: list[tuple[str,str | None ]] = []

    with path.open("r", encoding="utf-8") as file:
        for raw_line in file:
            line = raw_line.strip()

            if not line:
                continue

            if line.startswith(">"):
                headers.append(_parse_header(line))

            elif not headers:
                raise ValueError(
                    f"'{path}' does not begin with a Fa header."
                )
    if not headers:
        raise ValueError(
            f"'{path}' does not contain a Fa header."
        )

    return headers

def get_sequence(
    filepath: str | Path,
    *,
    identifier: str |  None = None,
    index: int | None = None,
) -> SequenceRecord:
    """Return one fasta record by id or 0based index.

    Args:
        filepath: Path to fa file
        identifier: id of the record to load
        index: 0-based poition of the record to load

    Returns:
        the selected fasta record as a neutral SequenceRecord

    Raises:
        ValueError: if both of neither selector is provided
        
    """

    if (identifier is None) == (index is None) :
        raise ValueError(
            "Provide exactly one of 'index' or 'identifier' " 
        )
    
    if identifier is not None:
        identifier = identifier.strip()

        if not identifier:
            raise ValueError(
                "'identifier' must not be empty"
            )

    if index is not None and index <0 :
        raise ValueError(
            "'index' must not be negative"
            )
    
    path = Path(filepath)

    current_index = 0

    seen_header = False

    selected_identifier: str | None = None
    selected_description: str | None = None
    sequence_parts: list[str]  = []

    with path.open("r", encoding="utf-8") as file:
            for raw_line in file:
                line = raw_line.strip()  
                
                if not line:
                    continue
                
                if line.startswith(">"):
                    if selected_identifier is not None:
                        break
                
                    seen_header = True

                    current_identifier, current_description = _parse_header(line)

                    matches = (
                        current_identifier == identifier
                        or current_index == index
                    )

                    if matches:
                        selected_identifier = current_identifier
                        selected_description = current_description

                    current_index +=1

                    continue
                if not seen_header:
                    raise ValueError(
                        f"'{path}' does not begin with a Fa header"
                    )
            
                if selected_identifier is not None:
                    sequence_parts.append(
                        "".join(line.split())
                    )

    if selected_identifier is None:
        target = (
            identifier
            if identifier is not None
            else f"index {index}"
        )


        raise ValueError(
            f"No seq found matching '{target}' in '{path}'."
        )

    sequence = "".join(sequence_parts)

    if not sequence:
        raise ValueError(
            f"seq '{selected_identifier}' in '{path}'"
            "does not contain sequence data"
        )

    
    return SequenceRecord(
        identifier =  selected_identifier,
        description = selected_description,
        sequence = sequence,
    )