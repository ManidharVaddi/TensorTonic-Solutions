import numpy as np

def leaky_relu(x: list | float, alpha: float = 0.01) -> np.ndarray:
    """
    Returns elementwise Leaky ReLU values as a NumPy array matching the input shape.
    """
    # Write code here
    arr = []
    if isinstance(x, list):
        arr = [ele if ele >= 0 else ele * alpha for ele in x]
        
    elif isinstance(x, float):
        if x < 0:
            return np.array(alpha*x)
        else:
            return np.array(x)

    return arr
            
            
        
