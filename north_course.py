"""Continuous street stationing. GIS and Blender share one set of orientations."""
import numpy as np
from math import dist,atan2,hypot
from north_domain import street
from bisect import bisect_right
from functools import lru_cache

class Course:
    def __init__(self,ids):
        ps=[];ww=[];self.starts={}
        for i in ids:
            w,row=street()['profiles'][str(abs(i))]
            if i<0:row=row[::-1]
            if ps and dist(row[0][:2],ps[-1][:2])>.05:
                if dist(row[-1][:2],ps[-1][:2])>.05:raise ValueError(i,'gap',ps[-1],row[0])
                row=row[::-1]
            if ps:row=row[1:]
            self.starts[i]=max(0,len(ps)-1)
            ps.extend(row);ww.extend([w]*len(row))
        xyz=np.array(ps)
        s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(xyz[:,:2],axis=0),axis=1))]
        self.s=s.tolist();self.size=float(s[-1])
        self.starts={i:self.s[k] for i,k in self.starts.items()}
        n=np.gradient(xyz[:,:2],axis=0);n/=np.maximum(.0001,np.linalg.norm(n,axis=1))[:,None]
        self.rows=np.column_stack([xyz,n,ww]).tolist()
    def at(self,s):
        k=max(0,min(len(self.s)-2,bisect_right(self.s,s)-1))
        t=(s-self.s[k])/max(.001,self.s[k+1]-self.s[k])
        a,b=self.rows[k:k+2]
        x,y,z,u,v,w=[x+t*(y-x)for x,y in zip(a,b)]
        j=max(.01,hypot(u,v))
        return x,y,z,u/j,v/j,w
    def world(self,p):
        s,d=p
        x,y,z,u,v,w=self.at(s)
        return x+d*v,y-d*u,z
    def yaw(self,s):
        x,y,z,u,v,w=self.at(s)
        return atan2(v,u)
    def here(self,s,d):
        from north_street import support
        x,y,_=self.world((s,d))
        return x,y,support(x,y)

ROUTES={
 'Triangle S':[37031480,3552303,389720415,188001747,39020683],
 'Triangle W':[36990479,1513673687,426430424,36996524],
 'Queens':[203026158,37372355,39020684],
 'University Road':[949386963,4315794],
 'Woodland Road':[194089144],
 'Woodland North':[157013473,203025715,1351801045,203025711,729748505,729748506,1351801043],
 'Tyndall':[4315919],
 'Walk':[1306937828,4315922,4315921],
 'Perry and Park Row':[25663302,193802635,1379326419,422095171,193802634,25663277,193802639,1379326412,1379326404,1379326422,1379326415,727163717],
 'Lower Park Row':[-1382258036,-25632164,-1005325382],
 'Church Lane':[42880959],
 'St Michaels Hill':[177586107,37354496,177586106,203007426,1379326423],
 'Cantocks':[585972311],
 'Cantocks mouth':[25632248],
 'Royal Fort':[4315920],
 'Fort Lodge':[296335306],
 'Colston':[1379326403,177586094,25632209,-179090969]}
@lru_cache(None)
def route(key):return Course(ROUTES[key])
