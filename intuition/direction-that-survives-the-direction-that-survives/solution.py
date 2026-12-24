import numpy as np

def settle(rule, start):
    pond = np.array(start, dtype=float)
    
    # Step forward year by year until the mix stabilizes
    for _ in range(1000):
        next_pond = rule @ pond
        
        # Annual growth rate is total next year / total this year
        growth = np.sum(next_pond) / np.sum(pond)
        
        # Normalize to get [tadpole share, frog share] adding to 1
        mix = next_pond / np.sum(next_pond)
        old_mix = pond / np.sum(pond)
        
        # Stop once the shares stop changing
        if np.allclose(mix, old_mix, atol=1e-10):
            return mix, growth
            
        pond = next_pond
        
    return mix, growth
