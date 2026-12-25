from typing import Any, Callable
import numpy as np

#Here we have the definition of our main class, RandomInput and it defines how our models will work
#class RandomInput:
#def sample(self, rng):
#what the daughter classes returns will vary, so we leave that unspecified
#
#Now for the Model daughter class, here i will use the recently specified RandomInput class
#
#class Model(RandomInput):
#def __init__(self, model):
#        self.model = model .to store the function to be used later
#Now the function can be called and get the seed inputed 
#    def sample(self, rng):
#        return self.model(rng)

#The constant and empirical classes look a lot like the old if statements

#class Constant(RandomInput):
#first takes the value from the input, and then returns it...
#    def __init__(self, value):
#        self.value = value
#   def sample(self, rng):
#        return self.value

#class Empirical(RandomInput):
#I will extract the data from the input and then use rng.choise to chose random values from the data
#def __init__(self, observations):
#        self.observations = observations
#    def sample(self, rng):
#        return rng.choice(self.observations)

#Here i define the class RandomInput and the underclass Model(RandomInput)

class RandomInput:
    """Basic class for representing random variables""" 
    def sample(self, rng: np.random.Generator) -> Any:
        ... # unspecified - this is going to be different across different kinds of inputs

class Model(RandomInput):
    """
    Class for a user model that takes random variables as input
    """
    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        self.model = model

    def sample(self, rng: np.random.Generator) -> Any:
        return self.model(rng)

#Now i can add the other required distributions

class Constant(RandomInput):
    """
    Class for the Constant distribution model that takes random variables as input
    """
    def __init__(self, value: Any) -> None:
        #stores value as an atribute
        self.value = value

    def sample(self, rng: np.random.Generator) -> Any:
        return self.value

class Empirical(RandomInput):
    """
    Class for the Empirical distribution model that takes random variables as input
    """
    def __init__(self, observations: list) -> None:
        self.observations = observations

    def sample(self, rng: np.random.Generator) -> Any:
        return rng.choice(self.observations)
