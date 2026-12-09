from genome_toolkit.algorithms import (
    count_kmer,
    find_most_frequent_kmers,
)
from genome_toolkit.sequence import DNA

bio_seq = DNA(
    identifier="seq1",
    description="Test DNA sequence",   # optional
    sequence="AATTTTAAAAC",
)

kmer = "AA"
k_len = 3


print(bio_seq.model_dump_json(indent=2))