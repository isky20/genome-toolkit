from genome_toolkit.algorithms import (
    count_kmer,
    find_most_frequent_kmers,
)
from genome_toolkit.sequence import DNA
from genome_toolkit.load import text, fasta


from pathlib import Path

SAMPLES_DIR = Path(__file__).resolve().parent / "samples"

FASTA_FILE = SAMPLES_DIR / "sample.fasta"

fasta_header = fasta.get_headers(FASTA_FILE)

for ps, header in enumerate(fasta_header):
    print(ps, header)

fasta_record = fasta.get_sequence(FASTA_FILE, index= 1)

dna = DNA.model_validate( fasta_record, from_attributes=True)

seq = dna.sequence
kmer = "AA"
k_len =3

print(f"sequence: {seq}")
print(f"k-mer: {kmer}")
print(f"repeats found: {count_kmer(seq, kmer)}")
print(f"most freq k-mer: {find_most_frequent_kmers(seq, k_len)}")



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