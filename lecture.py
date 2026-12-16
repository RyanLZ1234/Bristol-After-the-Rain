"""Museum Lecture Theatre and three-bay link, Bristol.
Replaces the tall temporary store prism. Do not replace the gallery block.
"""
from lecture_fabric import *
import lecture_gate as gate
import lecture_hall as hall
import lecture_portrait as entry

def build():
    r=Random(1282082)
    with frame(*ax.museum(0.,0.),0.,ax.A+ax.M):
        gate.gate(r)
        gate.store(r)
        hall.wall(r)
        hall.hull(r)
        hall.pitched(r)
        entry.gable(r)
        entry.bridge(r)
