#Histogram Example
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot([0,1,2,3,4,5])

plt.show() # type: ignore

#Kernel Density Estimate Example
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot([0, 1, 2, 3, 4, 5], kind="kde")

plt.show() # type: ignore

#Normal Distribution Example
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(random.normal(size=1000), kind="kde")

plt.show() # type: ignore

#Binomial Distribution Example
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(random.binomial(n=10, p=0.5, size=1000))

plt.show() # type: ignore

#Comparing Normal and Binomial Distributions
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

data = { # type: ignore
  "normal": random.normal(loc=50, scale=5, size=1000),
  "binomial": random.binomial(n=100, p=0.5, size=1000)
}

sns.displot(data, kind="kde") # type: ignore

plt.show() # type: ignore

#Poisson Distribution Example
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(random.poisson(lam=2, size=1000))

plt.show() # type: ignore

#Comparing Normal and Poisson Distributions
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

data = { # type: ignore
  "normal": random.normal(loc=50, scale=7, size=1000),
  "poisson": random.poisson(lam=50, size=1000)
}

sns.displot(data, kind="kde") #type: ignore

plt.show() # type: ignore

#Comparing Binomial and Poisson Distributions
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

data = {
  "binomial": random.binomial(n=1000, p=0.01, size=1000),
  "poisson": random.poisson(lam=10, size=1000)
}

sns.displot(data, kind="kde")

plt.show() # type: ignore

#Uniform Distribution Example
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(random.uniform(size=1000), kind="kde")

plt.show() #type: ignore

#Logistic Distribution Example
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(random.logistic(size=1000), kind="kde")

plt.show() #type: ignore

#Comparing Normal and Logistic Distributions
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

data = {
  "normal": random.normal(scale=2, size=1000),
  "logistic": random.logistic(size=1000)
}

sns.displot(data, kind="kde")

plt.show() # type:ignore

#Exponential Distribution Example
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(random.exponential(size=1000), kind="kde")

plt.show() #type: ignore

#Chi-Square Distribution Example
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(random.chisquare(df=1, size=1000), kind="kde")

plt.show() #type: ignore

#Rayleigh Distribution Example
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(random.rayleigh(size=1000), kind="kde")

plt.show() #type: ignore

#Pareto Distribution Example
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(random.pareto(a=2, size=1000))

plt.show()#type: ignore

#Zipf Distribution Example
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

x = random.zipf(a=2, size=1000)
sns.displot(x[x<10])

plt.show()#type: ignore