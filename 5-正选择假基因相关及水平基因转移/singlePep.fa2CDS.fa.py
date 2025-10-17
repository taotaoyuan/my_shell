import sys,os,re,glob
path = sys.argv[1] #path to cds
SingleCopyOrthologGroups = sys.argv[2]#path to SingleCopyOrthologGroups

dicta = {}
cdses = glob.glob('%s/*.fasta' %path) #the character must be .fasta
for cds in cdses:
	print (cds)
	with open(cds) as CDS:
		for line in CDS:
			line = line.strip()
			if line.startswith('>'):
				line = line.lstrip('>') #remove the '>'
				gene_num = line.split('=')[0] 
			else:
				if gene_num in dicta:
					dicta[gene_num] += line #the use of the 'key-value' pair
				else:
					dicta[gene_num] = line
#cds2 = sys.argv[3] #Gypaetus_barbatus
#cds2 = '/home/zdh/Projects/Gypaetus_barbatus/Genome_anotation/homology04/Gypaetus_barbatus.fasta'
#cds3 = sys.argv[4] #Gyps_himalayensis
#cds3 = '/home/zdh/Projects/Gyps_himalayensis/Genome_anotation/Gene_prediction/evm20190127/03.run_evm/get_cds/Gyps_himalayensis.fasta'
#cds4 = sys.argv[5]
#cds4 = '/home/zdh/Projects/Buteo_hemilasius/Genome_anotation_V2/Gene_prediction/homology20190127/Buteo_hemilasius.fasta'

os.mkdir('SingleCopyCds')
fases = os.listdir(SingleCopyOrthologGroups)
for fas in fases:
	fasfile = '%s/%s' %(SingleCopyOrthologGroups,fas)
	out = open('SingleCopyCds/%s' %fas,'w')
	with open(fasfile) as FAS:
		for line in FAS:
			if line.startswith('>'):
				line = line.strip()
				line = line.lstrip('>')
				#lines = line.split('|')
				if line in dicta:
					out.write('>%s\n%s\n' %(line,dicta[line]))
				else:
					print ('%s!!!!!!!!!!!!!!!!!!!!!!!!!!' %line)
