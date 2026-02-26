from scipy.stats import norm
from scipy.stats import t


z = -2.00
p_value = 2 * norm.cdf(z)
print(p_value)

z = 1.645
p_value = 1.645 * norm.cdf(z)
print(p_value)



from scipy.stats import t

t_value = 2.0
df = 10

p = t.cdf(t_value, df)
print(p)

from scipy.stats import t
import math

x_bar = 35
mu0 = 30        # esempio, cambia con il tuo valore
s = 8           # deviazione standard campionaria (metti la tua)
n = 16

t_value = (x_bar - mu0) / (s / math.sqrt(n))
df = n - 1

p_value = 2 * t.cdf(-abs(t_value), df)

print("t =", t_value)
print("p-value =", p_value)
