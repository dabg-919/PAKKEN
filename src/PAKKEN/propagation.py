from collections.abc import Callable
import numpy as np
from .kinds import RandomInput

#The pseudocode for this new version of my montecarlo package will be a bit simpler
#def montecarlo(rng: np.random.Generator, inputs: list[Randominput], function: Callable, n:int)-> np.ndarray:
#Empty list for samples that have been used in the desired function = []
#for the requiered ammount of samples:
#   empty list for generated value
#   for every space in the input list:
#       generate a sample using the inputs sample method and the random number generator
#       save the sample in the empty list
#   use the inputed function on the sample list
#   save the result in the empty list from the begining
#return the list with the function output


def montecarlo(rng: np.random.Generator, inputs: list[RandomInput], function: Callable[..., float], n: int) -> np.ndarray:
    """
    Propagate uncertainties through self defined function
    using Monte Carlo!

    Args:
        rng: NumPy random number generator.

        inputs: List of RandomInput objects used to generate random samples. Includes Normal, Poisson, Constant, Empirical and Uniform. Custom inputs can also be used by implementing the Model sample method.

        function: Function that takes the generated input values and returns a numerical result.

        n: Number of Monte Carlo samples to generate.

    Returns:
        NumPy array containing all propagated sample values.
    """
    f_samples = []

    for i in range(n):

        values = []

        for input in inputs:

            sample = input.sample(rng)
            values.append(sample)

        results = function(*values) #The star packs the list out if the result of the simulation is a list of arrays
    
        f_samples.append(results) #Saving the distribution output
    
    #Now we will save the results
    
    return np.array(f_samples)