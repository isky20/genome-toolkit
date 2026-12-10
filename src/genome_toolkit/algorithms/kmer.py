def count_kmer(seq: str, k: str) -> int:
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

def find_most_frequent_kmers(seq: str, k_len: int) -> list[str]:
    '''
    Find the most frequent k-mers of a given length in a DNA string.

    Parameters:
        seq (str): the DNA sequence to search in.
        k_len (int): the length of the k-mers to search for.

    Returns:
        list: the most frequent k-mers in the DNA string.
    '''
    # 1. dict to store k-mer frequencies
    kmer_freq = {}

    # 2. Scan the DNA string for k-mers of length k_len
    #    and count how often each one occurs.
    for i in range(len(seq)- k_len +1):
            kmer = seq[i:i+k_len]
            if kmer in kmer_freq:
                kmer_freq[kmer] += 1
            else:
                kmer_freq[kmer] =1

            # 3. highest value in the dic
            highest_freq = max(kmer_freq.values())      # <- inside the loop

    return [                                    # <- inside the loop
        kmer for kmer, freq in  kmer_freq.items()
        if freq == highest_freq
    ]
