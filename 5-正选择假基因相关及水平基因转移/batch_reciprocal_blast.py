import sys,re,os

query = sys.argv[1]
ref_path = sys.argv[2]

fass = os.listdir(ref_path)
for fas in fass:
	if not fas.endswith('aa.fas'):
		continue
	
	fas_ = '%s/%s' %(ref_path,fas)
	reciprocal_bestCMD = 'nohup perl /home/lx_sky6/yt/script/ZDH_scripts/RBH/bin/reciprocal_best_ortholog.pl  %s %s > reciprocal.log' %(query,fas_)
	os.system(reciprocal_bestCMD)
	#print (reciprocal_bestCMD)





