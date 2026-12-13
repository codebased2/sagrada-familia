# Workbench light in this window only.
twilight='blue' in options
h.color_type='OBJECT'
h.show_shadows=False
h.curvature_ridge_factor=1.03;h.curvature_valley_factor=1.46
h.cavity_ridge_factor=.62;h.cavity_valley_factor=1.89
h.show_specular_highlight=False
S.display.matcap_ssao_distance=1.23
S.display.matcap_ssao_samples=32
S.display.matcap_ssao_attenuation=1.17
h.background_type='THEME'
g=P.themes[0].view_3d.space.gradients
g.background_type='LINEAR'
if twilight:g.high_gradient=(.098,.183,.36);g.gradient=(.201,.437,.701)
else:g.high_gradient=(.145,.152,.176);g.gradient=(.318,.346,.398)
if 'sl' in options:
 study=Q/('Alba.sl' if twilight else 'Guix.sl')
 l=P.studio_lights.load(str(study),'STUDIO')
 h.studio_light=l.name
for o in S.objects:
 if o.type not in ('MESH','CURVE','FONT') or not o.visible_get():continue
 c=o.users_collection[0].name if o.users_collection else ''
 if 'Accés de Sardenya' in c:continue
 col=(.755,.733,.697)
 if c=='08   Grua i cistelles':col=(.47,.438,.393)
 elif c.startswith(('01   Mare de Déu','06   Lluc','05   Marc','03   Mateu','04   Joan','02   Jesucrist')):col=(.602,.618,.647)
 if 'Estel de vidre' in o.name:col=(.938,.958,.99)
 if o.name.startswith('Relleus de ponent • 000.002'):col=(.883,.853,.813)
 if o.name.startswith('Sagristia • ponent'):o.hide_set(True)
 o.color=(*col,1.)
log('light preset',h.studio_light)
