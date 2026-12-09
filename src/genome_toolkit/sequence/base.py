from pydantic import BaseModel, ConfigDict, Field

from collections.abc import Iterator

class Sequence(BaseModel):
    """Base Model shared by bio;ogical se types."""

    model_config = ConfigDict(
        frozen= True,
        extra="forbid",
        str_strip_whitespace=True,
    )

    identifier: str = Field(min_length=1)
    description: str | None = None
    sequence: str = Field(min_length=1)


    def __len__(self) -> int:
        """Return the number of symbols in the seqence."""
        return len(self.sequence)

    def __getitem__(self, index: int|slice) -> str:
        """Return one symnol or a seq slice."""
        return self.sequence[index]

    def __iter__(self) -> Iterator[str]:
        """Iterate over seq symbols"""
        return iter(self.sequence)