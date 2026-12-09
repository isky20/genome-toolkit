class genomeToolkit:
    def __init__(self):
        print("Genome Toolkit initiated \n")
    
    def count_kmer(self, seq, k):
        '''
        Counts repeating k-mers in a seq, 
        inculdes overlapping k-mers.

        Parameters:
            seq(str) : the DNA sequence to serach in.
            k(str) : The specific k-mer to search for in the sequence.

        Returns:
            int: the number of times the k-mer appears in the sequence.
        '''
        k_count =0
        for pos in range(len(seq)- (len(k)-1)):
            if seq[pos:pos + len(k)] == k:
                k_count += 1
        return k_count

    def find_most_frequent_kmers(self, seq, k_len):
        
        '''
        find the most frequent k-mers of given length in a DNA string

        Parameters:
            seq(str) : the DNA sequence to serach in.
            k_len(int) : the length of the k-mers to search for.

        Returns:
            list: the list of the most frewuent k-mer in the DNA string.
        '''
        # dic to store k-mer frequencies
        kmer_freq = {}

        # 2. Scan the DNA string for k-mers of length k,
        # and count how often each one occurs.

        for i in range(len(seq)- k_len +1):
            kmer = seq[i:i+k_len]
            if kmer in kmer_freq:
                kmer_freq[kmer] += 1
            else:
                kmer_freq[kmer] =1
        
        # 3. highest value in the dic

        highest_freq = max(kmer_freq.values())

        return [
            kmer for kmer, freq in  kmer_freq.items()
            if freq == highest_freq   
        ]
