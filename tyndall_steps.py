"""Shared set-out for entrance openings, treads, rails and saved mesh QA.
Directions (ds,dd) point uphill. Heights here refer to the visible surface.
"""
from math import sin,cos
from typing import NamedTuple
from north_course import route

class Flight(NamedTuple):
    name:str
    s:float
    d:float
    ds:int
    dd:int
    width:float
    length:float
    number:int
    bottom:float
    top:float
    rails:tuple
    def at(self,t,u=0.):
        return self.s+t*self.ds+u*self.dd,self.d+t*self.dd-u*self.ds
    def pos(self,t,u,z):
        x,y,_=route('Tyndall').world(self.at(t,u))
        return x,y,z
    def level(self,index):
        return self.bottom+(self.top-self.bottom)*index/self.number
    @property
    def step(self):return self.length/self.number

# Elevation ranges are not claimed as survey of the individual door sills.
FLIGHTS=(
    Flight('ASSL',46.101,8.723,0,1,6.819,1.696,5,76.376,77.198,(-3.254,-.021,3.254)),
    Flight('No 5',88.308,12.388,0,1,24.021,1.376,4,77.361,77.913,(-11.841,-4.181,4.208,11.841)),
    Flight('Senate',170.706,7.441,0,1,4.174,1.89,6,74.796,75.704,(.034,)),
    Flight('Physics',110.721,-11.47,0,-1,5.851,2.825,9,77.049,78.425,(-2.701,-.921,.933,2.701)),
    Flight('Physics return',104.496,-16.508,1,0,2.215,2.716,8,77.192,78.425,(-.986,.986)),
    Flight('NSQI',65.426,-6.496,0,-1,4.871,1.944,6,77.181,78.101,(-2.249,.007,2.249)),
    Flight('NSQI door',65.467,-9.368,0,-1,3.596,1.337,5,78.101,78.811,(-1.675,1.675)),
    Flight('NSQI east',57.471,-10.597,1,0,2.183,1.979,6,77.134,78.101,(-.986,.986)),
    Flight('NSQI west',73.748,-10.424,-1,0,2.174,1.863,5,77.326,78.101,(-.98,.98)))
REPLACES={1160680075,1160680077,1160680099,1160680101,1160680104,1160680106,1177096415,1177096441}
