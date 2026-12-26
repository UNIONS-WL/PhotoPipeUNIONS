import numpy as np
from astropy.io import fits
import sys

fname = sys.argv[1]
band = sys.argv[2]

hdu = fits.open(fname)

cat = hdu[1].data

col = "MAG_GAAP_"+band
mag = cat[col]
mask = np.equal(mag,-99)
print("%5.1f" % (np.sum(mask)/np.shape(mask)[0]*100))
