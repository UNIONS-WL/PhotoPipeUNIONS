import numpy as np
from astropy.io import fits
import sys

fname = sys.argv[1]

hdu = fits.open(fname)

image = hdu[0].data

npix = np.prod(image.shape)

mask0 = (image>0)
mask = (image>1E-5)

print(np.sum(mask0)/npix, np.sum(mask)/npix)
