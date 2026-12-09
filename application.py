from genome_toolkit import genomeToolkit

gt = genomeToolkit()

seq= "AAAAAGTTTTGA"
kmer = "AA"
print(gt.count_kmer(seq, kmer))