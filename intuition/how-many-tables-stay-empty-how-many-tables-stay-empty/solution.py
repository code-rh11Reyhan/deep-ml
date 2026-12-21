def expected_empty(customers, popularity):
    # customers: how many customers come in tonight
    # popularity: popularity[i] is the chance a customer picks table i (they add up to 1)
    # return how many tables nobody picks, on average
    empty_tables = 0;
    for i in range(len(popularity)):
        empty_tables += (1-popularity[i])**customers
    
    

    return empty_tables
