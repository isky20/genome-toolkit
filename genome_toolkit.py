class genomeToolkit:
    def __init__(self):
        print("Genome Toolkit initiated")
    
    def count_kmer(self, seq, k):
        '''
        counts repeating k-mers in a seq.
        inculdes overlapping k-mers
        '''
        k_count =0
        for pos in range(len(seq)- (len(k)-1)):
            print(seq[pos:pos + len(k)],"=", k)
            if seq[pos:pos + len(k)] == k:
                k_count += 1
        return k_count

