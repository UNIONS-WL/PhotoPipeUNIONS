import pyarrow.dataset as ds
import sys

zcat   = sys.argv[1]
RAmin  = float(sys.argv[2])
RAmax  = float(sys.argv[3])
DECmin = float(sys.argv[4])
DECmax = float(sys.argv[5])
outfile = sys.argv[6]

dataset = ds.dataset(zcat, format="parquet")

table = dataset.to_table(
    columns=["ra", "dec", "zspec", "zspec_err", "wspec", "ref"],          # only read these columns
    filter=(ds.field("ra") > RAmin) & (ds.field("ra") < RAmax) & (ds.field("dec") > DECmin) & (ds.field("dec") < DECmax) & (ds.field("zspec") > 0.) & (ds.field("wspec") > 0.9),
)
df = table.to_pandas()

df.to_csv(outfile, sep=" ")
