def typical(values):
    # values: a list of numbers
    # return one number that stands for the whole list
    summation = 0
    for i in range(len(values)):
        summation += values[i]
    
    return summation/len(values)
