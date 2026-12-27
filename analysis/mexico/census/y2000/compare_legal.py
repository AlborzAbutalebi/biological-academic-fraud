# Read alternative marital covariate data, feed the same fitting function after loading once.
import numpy as np,run
arr=np.load('legal.npy')
mask=arr[0]>0
run.n,run.w,years,lp,p,lower,upper=arr[:,mask]
run.Y=np.column_stack([years,lp+p,lower,upper,lp,p])/run.w[:,None]
run.sex,run.birth,run.age,run.urban,run.mar,run.stay=np.array(np.unravel_index(np.where(mask)[0],(2,32,48,2,2,2)))
run.sex+=1;run.birth+=1;run.age+=18
run.yr=2000-run.age
print(np.array([line.split()[2:] for line in open('legal.log') if line.startswith("flow")],int).reshape(32,2,-1).sum(axis=0))
for k in [1,2]:print(k,run.fit(k))
