import numpy as np
from .kinds import RandomInput

#the definition of the Poisson, Normal and Uniform distributions will also be a lot alike the old montecarlo if statements
#
#class Poisson(RandomInput):
#I will extract the lamda value from the input and then use rng.poisson to chose random values from the data
#def __init__(self, lam):
#        self.lam = lam
#    def sample(self, rng):
#        return rng.poisson(self.lam)
#
#it works the same way for the other distributions, only difference is
#for Normal, we store mean & std and then retun rng.normal(mean,std)
#while for Uniform, we store low & high as atributes and then it returns rng.uniform(low,high)

class Poisson(RandomInput):
    """
    Class for the Poisson distribution model that takes random variables as input
    """
    def __init__(self, lam: float) -> None:
        #stores lamda as atribute
        self.lam = lam

    def sample(self, rng: np.random.Generator) -> int:
        # draw random numbers using the provided lamda by calling the `sample` method
         return rng.poisson(self.lam)

class Normal(RandomInput):
    """
    Class for the Normal distribution model that takes random variables as input
    """
    def __init__(self, mean: float, std: float) -> None:
        # store mean and std as attributes
        self.mean = mean 
        self.std = std

    def sample(self, rng: np.random.Generator) -> float:
        # draw random numbers using the provided mean and std by calling the `sample` method
        return rng.normal(self.mean, self.std)

class Uniform(RandomInput):
    """
    Class for the Uniform distribution model that takes random variables as input
    """
    def __init__(self, low: float, high: float) -> None:
        #Stores low and high as attributes
        self.low = low
        self.high = high

    def sample(self, rng: np.random.Generator) -> float:
        return rng.uniform(self.low, self.high)