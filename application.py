from genome_toolkit import genomeToolkit

gt = genomeToolkit()

seq= "AAAAAGTTTTGA"
kmer = "AAAAA"
print(gt.count_kmer(seq, kmer))