import numpy as np
from astropy.io import fits
import sys

fname = sys.argv[1]

hdu = fits.open(fname)

cat = hdu[1].data

for band in ("u", "g", "r", "i", "z", "z2"):
    col = "MAG_GAAP_"+band
    mag = cat[col]
    mask = np.equal(mag,-99)
    print("%5.1f %2s" % (np.sum(mask)/np.shape(mask)[0]*100, band))
