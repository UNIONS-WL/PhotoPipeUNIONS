import numpy as np
from astropy.io import fits
import sys

fname = sys.argv[1]

hdu = fits.open(fname)

image = hdu[0].data

npix = np.prod(image.shape)

mask = np.greater(image,0.00001)

weightgt0pixels = np.sum(mask)

fraction = weightgt0pixels / npix

print("%5.1f" % (fraction*100.))
