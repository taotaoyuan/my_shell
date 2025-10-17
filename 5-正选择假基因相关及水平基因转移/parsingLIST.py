import sys,os,glob
#python $0 ./ /home/yjyang/project/00.software/CDS

path = sys.argv[1]
cds_path = sys.argv[2]
fastas = glob.glob('%s/*.aa.fas' %cds_path)
best_list = glob.glob('%s/*best.list' %path)

dicta = {}
for fasta in fastas:
	with open(fasta) as FAS:
		for line in FAS:
			line = line.strip()
			if line.startswith('>'):
				line = line.lstrip('>')
				title = line
			else:
				if title in dicta:
					dicta[title] += line
				else:
					dicta[title] = line

j=0
dictb = {}
for i in best_list:
	j += 1
	with open(i) as LIST:
		for line in LIST:
			lines = line.split()
			if lines[0] in dictb:
				dictb[lines[0]].append(lines[5])
			else:
				dictb[lines[0]] = []
				dictb[lines[0]].append(lines[5])
m=1			
os.mkdir('ortholog')
for key in dictb:
	m += 1
	#print (m,j,len(dictb[key]))
	if len(dictb[key]) == j:
		out = open('ortholog/ortholog%s.fasta'%m,'w')
		#out.write('>%s\n%s\n' %(chick,dicta[chick]))
		for member in dictb[key]:
			out.write('>%s\n%s\n' %(member,dicta[member]))
		out.close()
		
	
	
	
