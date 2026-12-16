"""Individual parcels, University Walk at Woodland Road."""
from random import Random
import oat_chapel,oat_hall,oat_service,oat_house
from oat_axis import COLLEGE,HOUSE
def build(i,group):
    if i==COLLEGE:
        oat_chapel.build(group,Random(5348914))
        oat_hall.build(group,Random(43215))
        oat_service.build(group,Random(10189))
    if i==HOUSE:
        oat_house.build(group,Random(907145))
