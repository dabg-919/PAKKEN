# A Python Package for Ease-of-use Uncertainty Propagation

## Why this exists
This package has been created to make uncerntainty propagation fast and simple, no matter which function or distribution you are working with.
Regular uncerntainty propagation often relies on calculating derivatives and using linear approximation. This package is an alternative, that uses the Monte Carlo method.

The package allows users to define their own input distributions or use existing data. It then propagates the uncertainties through a user defined function.
This makes it possible to estimate the resulting distribution, the mean, and its standard deviation!

## Installation
- First clone the repository from GitHub to a folder using the Terminal:

```python
"git clone https://github.com/dabg-919/PAKKEN.git"
```

- Then activate your conda environment: 

```python
"conda activate <YOUR ENVIRONMENT>"
```

- Navigate to the folder that contains the downloaded pyproject.toml file, and install the package using:

```python
"pip install -e ."
```

## Main API
The package uses a class of input called RandomInput(). Every input class has a sample() method that takes a NumPy random number generator (rng) and returns a sampled value. 

The package has the following input classes to be used in the Monte Carlo function:

- Normal(mean, std): Generates random values from a normal distribution with the specified mean and standard deviation.

- Uniform(low, high): Generates random values from a uniform distribution between the specified lower and upper bounds.

- Poisson(lam): Generates random values from a poisson distribution with the specified lambda.

- Constant(value): Always returns the same value

- Empirical(observations): Randomly choses values from the provided observations.

- Model(model): Allows users to use their own function for generating random values. This function must take a NumPy random number generator as input.

The main function is montecarlo(rng, inputs, function, n).

It takes:
- rng: A NumPy random number generator.

- inputs: A list of input objects: Normal, Poisson, Uniform, Constant, Empirical or Model.

- function: A user defined function that uses the generated input values.

- n: The number of Monte Carlo samples.
 
It returns all the results as a NumPy array.

## Example

Here is an example that shows how to propagate uncertainties through a function.

```python
import numpy as np
from PAKKEN import Normal, Uniform, Constant, montecarlo, Empirical, Model

rng = np.random.default_rng(67)

n_samples = 10_000

#i will define the input distributions
inputs = [Normal(10.0, 0.1), Normal(np.pi/180 * 35.0, np.pi/180 * 1.0)]

#defining the cannon function
def R(v, theta):
g = 9.82
return (v**2 / g) * np.sin(2 * theta)

#i will propagate the uncertainties
results = montecarlo(rng, inputs, R, n_samples)

#results
print("Number of samples:", len(results))
print("Mean:", np.mean(results))
print("Standard deviation:", np.std(results))

#Example using Constant, Empirical and Model

inputs = [Constant(9.82),Empirical([1, 2, 3, 4, 5]),Model(lambda rng: rng.normal(10, 0.5))]

def function(g, x, y):
    return g * x + y

results = montecarlo(rng, inputs, function, n_samples)

#results
print("Number of samples:", len(results))
print("Mean:", np.mean(results))
print("Standard deviation:", np.std(results))
```