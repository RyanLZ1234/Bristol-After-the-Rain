"""Check the independent side trip through 40A. Run with the saved blend.
The path is an approximate visual reconstruction, not accessibility guidance.
"""
import bpy,sys,os,math,csv
sys.path.insert(0,os.getcwd())
import folk
from mathutils import Vector
s=bpy.context.scene
dg=bpy.context.evaluated_depsgraph_get()
def route(v,dx=0,eye=1.641):
    if v<0:return folk.place(folk.axis(0)+dx,v,24.695+eye)
    if v<27:return folk.walk(v,dx,eye)
    return folk.place(folk.axis(27)+dx-.153*(v-27),v,folk.level(27)+eye)
def trace(src,d,limit=4):
    ok,pt,normal,ix,obj,mat=s.ray_cast(dg,Vector(src),Vector(d).normalized(),distance=limit)
    if not ok:return None,'-'
    return pt,obj.name
def check():
    tests=[];bad=[];foot=[];ceiling=[];errs=[];steps=[]
    for side in (0.,-.211,.211):
        prev=None
        for j in range(-20,341):
            a=route(j/10,side);b=route((j+1)/10,side)
            vec=Vector(b)-Vector(a);contact,name=trace(a,vec,vec.length+.012)
            down,pos=trace(a,(0,0,-1))
            above,roof=trace(a,(0,0,1))
            head=above.z-a[2] if above else 40.
            ceiling.append(head)
            if contact or head<.271:bad.append((side,j/10,name,roof,round(head,3)))
            err=round(down.z+1.641-a[2],3) if down else 999
            rise=down.z-prev if down and prev else 0
            if side==0 and rise>.123:steps.append([round(j/10,2),round(rise,3)])
            if abs(err)>.186 or abs(rise)>.226:foot.append((side,j/10,pos,err,round(rise,3)))
            errs.append(abs(err))
            prev=down.z if down else None
            tests.append([j/10,side,*[round(n,4) for n in a],err,round(rise,4),round(head,3),name,pos,roof])
    print('Folk House:',len(tests),'test sections, min above eye',round(min(ceiling),3),'floor max delta',round(max(errs),3),'rises',steps)
    print('Folk House: obstruction count',len(bad),bad[:8],'floor failures',len(foot),foot[:8])
    stem=os.path.splitext(os.path.basename(bpy.data.filepath))[0]
    with open('checks/'+stem+'-passage.csv','w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f)
        w.writerow('y offset x_world y_world eye_z diff rise headroom_above_eye obstruction floor ceiling'.split())
        w.writerows(tests)
    return not bad and not foot
if __name__=='__main__':check()
