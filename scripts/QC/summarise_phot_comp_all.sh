#!/bin/bash

export PYTHONPATH=@RUNROOT@/INSTALL/anaconda2/photopipe_env/bin/python2:@RUNROOT@/INSTALL/anaconda2/photopipe_env/lib/
export PYTHONPATH=${PYTHONPATH}:@RUNROOT@/INSTALL/anaconda2/bin/python2:@RUNROOT@/INSTALL/anaconda2/lib/

md=/arc/projects/unions/catalogues/unions/GAaP_photometry/UNIONS_DR6/
wd=/arc/projects/unions/catalogues/unions/GAaP_photometry/UNIONS_DR6_QC/phot_comp/

test ! -d $wd && mkdir -p $wd

survey=$1
MERGE=$2

python3 @RUNROOT@/@SCRIPTPATH@/QC/summarise_phot_comp.py $wd $MERGE $survey \
	> $wd/phot_comp_summary_${survey}_tile_${MERGE}.txt
