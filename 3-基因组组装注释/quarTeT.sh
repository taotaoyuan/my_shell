genome=/share/nas1/pengzw/project/AI415/04.assemble/11.gap/02.LR_Gapcloser/Results/iteration-5/gapclosed.fasta
contig=/share/nas1/pengzw/project/AI415/01.rawdata/ccs/BMK210401-AI415-ZX01-020008-8.ccs.fasta
export PATH=/share/nas1/yangp/01.software/minimap2/:$PATH
export PATH=/share/nas2/genome/biosoft/Python/3.7.3/bin/:$PATH
/share/nas2/genome/biosoft/Python/3.7.3/bin/python /share/nas1/yangp/01.software/quarTeT/quartet.py  GapFiller  -d  $genome -g $contig -t 20 --minimapoption \'-x map-hifi\'
