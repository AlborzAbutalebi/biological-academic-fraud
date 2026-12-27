import csv,statistics
rows=list(csv.DictReader(open('estimates.csv')))
p={r['table']:float(r['D']) for r in csv.DictReader(open('../04b/robustness.csv')) if r['dataset']=='ENE'}
def sel(tb,k):return float(next(r['beta'] for r in rows if r['sex']=='1' and r['spec']=='base' and r['table']==tb and r['outcome']==k))
x=[]
for t in ['A6','A8','A9','A10','A11']:
 a,b=sel(t,'six8'),sel(t,'zero8')
 x.append((t,p[t],a,b,abs(p[t]-a),abs(p[t]-b)))
 print(t,*['%.6f'%j for j in x[-1][1:]])
with open('categories.csv','w') as f:
 w=csv.writer(f);w.writerow(['Table','published_D','ENE_6_to_8','ENE_0_to_8','distance_6_to_8','distance_0_to_8']);w.writerows(x)
print('median absolute discrepancy',statistics.median(q[-2] for q in x),statistics.median(q[-1] for q in x))
for sex in '12':
 a,b=[next(r for r in rows if r['sex']==sex and r['spec']==s and r['table']=='A3' and r['outcome']=='years') for s in ['base','drop09']]
 print('Scale, baseline and drop09, relative fall',sex,*[float(r['beta'])*16*1.33 for r in [a,b]],1-float(b['beta'])/float(a['beta']))
