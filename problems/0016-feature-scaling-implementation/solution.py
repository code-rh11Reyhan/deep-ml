import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    # Your code here
    
    mini = np.min(data, axis = 0);
    maxi = np.max(data, axis = 0);
    avg = np.mean(data, axis = 0);
    stdv = np.std(data, axis = 0);
    standardized_data = np.round((data - avg)/stdv, 4)
    normalized_data = np.round((data-mini)/(maxi - mini), 4)

    return standardized_data, normalized_data