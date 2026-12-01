import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    ele, freq = np.unique(y, return_counts=True)
    
    res = 0.0
    for i in range(len(ele)):
        prob = freq[i]/len(y)
        res = res + (prob * np.log2(prob))

    return -1 * res
    