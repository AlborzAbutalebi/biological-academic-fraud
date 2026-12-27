"""Compare original appendix against new fits. Run from replication/census."""
import csv
from scipy.stats import t
with open('comparison.csv','w') as out:
 w=csv.writer(out);w.writerow(['year','sex','published_beta','our_beta','implied_years','state_cluster_95_low','state_cluster_95_high','p_state','drop09_beta','min_beta_drop_one','max_beta_drop_one'])
 for i,path in enumerate(['','y2000/']):
  for k in (1,2):
   r=next(x for x in csv.DictReader(open(path+'models.csv')) if x['sex']==str(k) and x['scenario']=='main' and x['outcome']=='years')
   beta,se=float(r['beta']),float(r['se_state'])
   drop={int(x['omitted_state']):float(x['years_beta']) for x in csv.DictReader(open(path+'omit_state.csv')) if x['sex']==str(k)}
   ci=t.ppf(.975,31)*se
   w.writerow([1995+5*i,k,[[.03581,.01732],[.02564,.01835]][i][k-1],beta,beta*16*1.33,beta-ci,beta+ci,2*t.sf(abs(beta/se),31),drop[9],min(drop.values()),max(drop.values())])
