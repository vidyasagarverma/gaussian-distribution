import numpy as np
def gaussian_kernel(x,mu, sigma_squared):
    return (1/np.sqrt(2*np.pi*sigma_squared))*np.exp(-((x-mu)**2)/(2*sigma_squared))
mu=4
sigma_squared=1
data=np.array([3,4,5])

for x in data:
    print(f"Gaussian kernel value for x={x}: {gaussian_kernel(x, mu, sigma_squared)}")