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


print(f'Sequence: {bio_seq.sequence}')
print(f'K-mer: {kmer}')
print(f'Repeats: {count_kmer(bio_seq.sequence, kmer)}')
print(f'most frewuent k-mer: {find_most_frequent_kmers(bio_seq.sequence,k_len)}')
print("part4")