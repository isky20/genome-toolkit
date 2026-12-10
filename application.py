from genome_toolkit.algorithms import (
    count_kmer,
    find_most_frequent_kmers,
)
from genome_toolkit.sequence import DNA
from genome_toolkit.load import text, fasta


from pathlib import Path

SAMPLES_DIR = Path(__file__).resolve().parent / "samples"

fasta_record = fasta.get_headers(SAMPLES_DIR/ "sample.fasta")

for header in fasta_record:
    print(header)

'''
record = text.get_sequence(SAMPLES_DIR/ "sample.txt")


dna = DNA.model_validate( record, from_attributes=True)

seq = dna.sequence
kmer = "AA"
k_len =3


print(f"sequence: {seq}")
print(f"k-mer: {kmer}")
print(f"repeats found: {count_kmer(seq, kmer)}")
print(f"most freq k-mer: {find_most_frequent_kmers(seq, k_len)}")
'''