# blocks the new mascot poses hold and sit on: python props.py
import bpy,sys
sys.argv=['x','none',.0] and ['x','p1']
src=open('blocks.py').read().split("if what in('layers','full'):")[0]
exec(src)
g.hide_render=True;S.cycles.samples=80
def clear():
    for o in list(bpy.data.objects):
        if o.type=='MESH' and o is not g:bpy.data.objects.remove(o)
cam((-1.1,-22,2.6),(0,0,.55),92,1300,900)
box(-1.55,0,3.1,W,h=.82,d=1.1);box(.62,.82,.7,U,h=.7,d=.8);go('slab');clear()
cam((-1.0,-20,5.0),(0,0,.5),92,1300,900)
box(-1.5,0,3,W,h=1.0,d=1.6);go('bench')
