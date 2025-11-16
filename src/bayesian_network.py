import numpy as np
import itertools

def distance(cell, gem_position): # this is used to determine the euclidian distance between agent cell and a gem
    """Calculate Euclidean distance between the current cell and the gem position."""
    # maybe add noise
    return np.sqrt(np.square(cell[0] - gem_position[0]) + np.square(cell[1] - gem_position[1]))

def manhattan_distance(v1, v2):
    return np.sum(np.abs(v1 - v2))

class BayesianNetwork:
    def __init__(self, grid_size, n_gems):
        self.grid_size = grid_size
        self.n_gems = n_gems
        self.G = np.full((grid_size, grid_size), 1.0 / np.square(grid_size)) # uniform distribution at the beginning
    
    def likelihood(self, current_cell, distances, gem_positions, lambda_param):
        """Compute likelihood of observing given distances, given gem positions."""
        # P(distance | gem_positions joint prob)
        return np.exp(-(manhattan_distance(distances, current_cell - gem_positions)) / lambda_param)
    
    def infer(self, cell, distances):
        """Update beliefs using inference by enumeration over all possible gem positions."""
        posterior = np.zeros((self.grid_size, self.grid_size))
        
        # ...
        # TO DO
        
        self.G = posterior
    
    def get_belief_distribution(self):
        """Return current belief distribution (posterior)."""
        return self.G
