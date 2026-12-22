import numpy as np
import sys
from astropy.stats import mad_std
import matplotlib as ml
ml.use('Agg')
import matplotlib.pyplot as plt

plt.rc('font', size=15)

base = sys.argv[1]
infile = sys.argv[2]
mag_min = float(sys.argv[3])
mag_max = float(sys.argv[4])
field = sys.argv[5]
band = sys.argv[6]

cat = np.loadtxt(infile)
mag = cat[:,2]
magref = cat[:,4]

filter1 = np.greater(magref,mag_min)
filter2 = np.less(magref,mag_max)
filter = filter1 * filter2

delta = mag[filter]-magref[filter]

print np.median(delta), mad_std(delta), np.mean(delta), np.std(delta), np.shape(delta)[0]

fig, ax = plt.subplots(1)
plt.title(field)
ax.set_xlabel(r"$"+band+"$")
ax.set_ylabel(r"$\Delta "+band+"$")
ax.set_xlim(mag_min-2.,mag_max+2.)
ax.set_ylim(-0.7,0.7)
#ax.xaxis.labelpad = -1
ax.yaxis.labelpad = -2
ax.scatter(mag[filter],delta, s=15., alpha=0.9, marker=".", edgecolors="none")
ax.plot([mag_min-2.,mag_max+2.], [0.,0.], "k:")
#ax.plot([0.,2.],[0.15,2.45], "k:")
#ax.plot([0.15,2.],[0.,1.55], "k:")
ax.text(mag_min-1.5, 0.6, r'N$ = $'     +str(np.shape(delta)[0]))
ax.text(mag_max-2.,  0.6, r'mean$ = $'  +str(np.round(np.mean(delta),decimals=3)))
ax.text(mag_max-2.,  0.5, r'$\sigma = $'+str(np.round(np.std(delta),decimals=3)))
ax.text(mag_max-2.,  0.4, r'median$ = $'+str(np.round(np.median(delta),decimals=3)))
ax.text(mag_max-2.,  0.3, r'NMAD$ = $'  +str(np.round(mad_std(delta),decimals=3)))
#ax.text(1.2, 0.25, r'$\eta_{0.15} = $'+outlier_rate015+"%")
plt.savefig(base+"_"+band+"_offset.png")
