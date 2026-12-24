# WARNING, 2026-12-24: the loop near the end switches the four walkers off in the render from frame 217. Two of them were still inside the picture of
# shot 2, so they vanished at the cut in every take. motion_map.py now fails this as "hidden". Do not copy that loop: route people out of the picture.
# B018 guide v7b: v6 camera/places/timing; walkers = head + one smooth body volume, no arms, no legs, no hanging strip. v6 is only read.
import bpy,bmesh,math,os
O='G:/Movie/E001_tools_lab_1540/v22_guide_nolimb/'; out=O+'B018_guide_v7c.blend'; assert not os.path.exists(out)
s=bpy.context.scene
for n in('Siamak','Elder','Carrier','Woman'):
    b=bpy.data.objects[n+' body']; a=bpy.data.objects['A_'+n]; H={g.index for g in b.vertex_groups if any(k in g.name for k in('Head','Neck','Jaw','Eye'))}
    bm=bmesh.new(); bm.from_mesh(b.data); d=bm.verts.layers.deform.verify()
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if sum(w for i,w in v[d].items() if i in H)<.5],context='VERTS'); bm.to_mesh(b.data); bm.free()
    for x in(' skirt',' strip'):
        o=bpy.data.objects.get(n+x)
        if o: bpy.data.objects.remove(o,do_unlink=True)
    B=a.data.bones; hp=B['Hips'].head_local; nk=B['Neck'].head_local; h=nk.z-hp.z
    gl=-(hp.z-.02)/h; prof=[(gl,.0),(gl,.12),(gl*.5,.155),(-.2,.175),(.0,.16),(.3,.145),(.6,.17),(.82,.175),(.93,.12),(1.02,.062),(1.06,0)]; seg=40; vs=[];fs=[]
    for u,r in prof:
        for k in range(seg): t=2*math.pi*k/seg; vs.append((hp.x+r*h/.5*1.12*math.cos(t),hp.y+(nk.y-hp.y)*max(0,min(1,u))+r*h/.5*.78*math.sin(t),hp.z+u*h))
    for i in range(len(prof)-1):
        for k in range(seg): fs.append((i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k))
    me=bpy.data.meshes.new(n+' volume'); me.from_pydata(vs,[],fs); me.polygons.foreach_set('use_smooth',[True]*len(fs)); me.materials.append(b.data.materials[0]); o=bpy.data.objects.new(n+' volume',me); b.users_collection[0].objects.link(o); o.parent=a
    chain=[x for x in('Hips','Spine','Spine1','Spine2') if x in B]; g=[o.vertex_groups.new(name=x) for x in chain]
    for i,v in enumerate(vs):
        u=max(0,min(.999,(v[2]-hp.z)/h))*(len(chain)-1); j=int(u); f=u-j; g[j].add([i],1-f,'REPLACE'); g[j+1].add([i],f,'ADD')
    o.modifiers.new('Armature','ARMATURE').object=a; print('Q',n,'h %.2f'%h,chain)
for o in [o for n in('Siamak','Elder','Carrier','Woman') for o in bpy.data.objects if o.name.startswith(n+' ') and o.type=='MESH']:
    for f,h in((1,False),(216,False),(217,True)): o.hide_render=h; o.keyframe_insert('hide_render',frame=f)
bpy.ops.wm.save_as_mainfile(filepath=out,compress=True); print('Q SAVED')
