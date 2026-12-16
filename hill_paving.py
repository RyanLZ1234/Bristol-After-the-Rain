"""The flags and the short gully setts of the northern hill."""
from north_domain import street,CACHE
from triangle_paving import slots,make
import numpy as np
FIELDS=[('Woodland channel',True),('Fry and Royal Fort side',False),
        ('Woodland downhill',False),('University crossing',True),
        ('Merchant Venturers',False),('Cantocks Close',False),('Woodland south channel',True),
        ('Merchant entrance',False),('Cantocks turning',False),
        ('Tyndall north',False),('Tyndall south',False),('Tyndall channel',True),
        ('Tyndall public aprons',False),
        ('Engineering hall',False),('Engineering wings',False),
        ('Royal Fort cycle bays',False),('Ada and garden wall',False),
        ('Cantocks Steps approach',False),('Tankard gulley stones',True),
        ('Tankard cycle forecourt',False),('Biomedical frontages',False),
        ('Garden gate flags',False),('University Walk verge',False),
        ('Entrance lay-by',True)]
def build(seats):
    grates=slots(seats)
    with np.load(CACHE/'hill.npz',allow_pickle=False) as d:
        assert str(d['stamp'])==street()['surface_hash'],'Re-run hill_prep after changing streets'
        data=dict(d)
        for tag,field in enumerate(FIELDS):make(data,tag,grates,field)
