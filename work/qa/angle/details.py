# Local view for Sardenya. Omit film foreground scenery from the opposite street and put the main jib at the photographed bearing.
hide=('03   Eixample','08   Arbrat','05   Traffic','10   Plaça Sagrada Família','09   Als carrers','11   Plaça Gaudí','12   Aplec i maniobres')
for ob in S.objects:
 if ob.type=='CAMERA':continue
 c=ob.users_collection[0].name if ob.users_collection else ''
 if ob.name.startswith(('Barcelona • urban streets','Barcelona • beyond the grid','Passeig •')) or c in hide:
  ob.hide_set(True)
swivel=bpy.data.objects.get('Giratòria')
if swivel:
 swivel.animation_data_clear()
 swivel.rotation_euler.z=math.radians(76.25)
for ob in S.objects:
 if ob.name=='Carretó':
  ob.animation_data_clear()
  ob.location.x=36.42
if 'gates' in options:
 exec(compile((Q/'gate.py').read_text(),'gate.py','exec'),globals())

