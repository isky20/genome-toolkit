from genome_toolkit.algorithms import (
    count_kmer,
    find_most_frequent_kmers,
)
from genome_toolkit.sequence import DNA
from genome_toolkit.load import text

from pathlib import Path

SAMPLES_DIR = Path(__file__).resolve().parent / "samples"


record = text.get_sequence(SAMPLES_DIR/ "sample.txt")

print(record.identifier)
print(record.sequence)
print(record.description)

'''
bio_seq = DNA(
    identifier="seq1",
    description="Test DNA sequence",   # optional
    sequence="AATTTTAAAAcC",
)

kmer = "AA"
k_len = 3


print(bio_seq.model_dump_json(indent=2))
'''