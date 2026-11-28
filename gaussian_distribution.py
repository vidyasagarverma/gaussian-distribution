import numpy as np
def gaussian_kernel(x,mu, sigma_squared):
    return (1/np.sqrt(2*np.pi*sigma_squared))*np.exp(-((x-mu)**2)/(2*sigma_squared))

def gm_pdf(x):
    weight1=0.7
    weight2=0.3
    mu1=3
    mu2=8
    sigma_squared1=1
    sigma_squared2=1
    pdf1=gaussian_kernel(x, mu1, sigma_squared1)
    pdf2=gaussian_kernel(x, mu2, sigma_squared2)
    return weight1*pdf1 + weight2*pdf2  

print(gm_pdf(3))
print(gm_pdf(8))