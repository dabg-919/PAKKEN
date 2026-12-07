from collections.abc import Callable
import numpy as np

# montecarlo(rng, inputs, function, n_samples):

    # Empty list for the samples

    #FOR each input distribution:
        #IF distribution is constant:
            #Generate constant values

        #IF distribution is normal:
            #Generate normally distributed values

        #IF distribution is poisson:
            #Generate poisson distributed values

        #IF distribution is empirical:
            #Randomly select values from the observations

    #FOR each sample:
        #Evaluates the function
        #Stores the result

    #RETURN all calculated results

###########################
# Now i need to add a new functionality for task 9
# Its the np.random.uniform package i will use, it needs an interval (low,high) and a size for the resulting sample
# so its input onto montecarlo would look like: input = [("uniform", low, high)

############################

#I want to define a function where i can input the type of distribution, the function to distribute over, and the variables
#So our montecarlo inputs will be a random number generator, a list, a function so we use callable and the ammount of simulations we want. It will return an array 
# A list could look like this inputs = [("normal", 10.0, 2.0),("poisson", 3.0),("constant", 5.0),("empirical", [1, 2, 3, 4, 5])]
def montecarlo(rng: np.random.Generator, input:list[tuple], function:Callable[..., float], n:int) -> np.ndarray:
    """
    Propagate uncertainties through self defined function
    using Monte Carlo!

    Args:
        rng: NumPy random number generator.
        input: List specifying the input distributions (Here included: "normal", "poisson", "constant", "empirical", "uniform")
            and their parameters.
        function: Function that takes the generated
            input values and returns a numerical result.
        n_samples: Number of Monte Carlo samples to generate.

    Returns:
        NumPy array containing all propagated sample values.
    """
    f_samples = []

    #Lets check the input with a for and if-loops and define the different places for input for the different accepted distributions

    for place in input:
        distribution = place[0]

        if distribution == "normal":
            mean = place[1]
            sigma = place[2]

            values = rng.normal(mean, sigma, n)
        elif distribution == "poisson":
            lam = place[1]

            values = rng.poisson(lam, n) 
        
        elif distribution == "constant":
            value = place[1]

            values = np.full(n, value) #gives an array with the same value repeated n times
        
        elif distribution == "empirical":
            observations = place[1]

            values = rng.choice(observations, size = n) #gives an array with random observations from the list

        elif distribution == "uniform":
            low = place[1]
            high = place[2]

            values = rng.uniform(low,high, n)
        
        f_samples.append(values) #Saving the distribution output
    
    #Now we will input the results in the chosen function

    results = function(*f_samples) #The star packs the list out if the result of the simulation is a list of arrays

    return results