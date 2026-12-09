from genome_toolkit import genomeToolkit

gt = genomeToolkit()

seq= "AATTTTAAAAC"
kmer = "AA"
k_len = 3


print(f'Sequence: {seq}')
print(f'K-mer: {kmer}')
print(f'Repeats: {gt.count_kmer(seq, kmer)}')
print(f'most frewuent k-mer: {gt.find_most_frequent_kmers(seq,k_len)}')
print("part4")