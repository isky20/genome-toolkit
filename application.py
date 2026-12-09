from genome_toolkit.algorithms import count_kmer, find_most_frequent_kmers


seq= "AATTTTAAAAC"
kmer = "AA"
k_len = 3


print(f'Sequence: {seq}')
print(f'K-mer: {kmer}')
print(f'Repeats: {count_kmer(seq, kmer)}')
print(f'most frewuent k-mer: {find_most_frequent_kmers(seq,k_len)}')
print("part4")