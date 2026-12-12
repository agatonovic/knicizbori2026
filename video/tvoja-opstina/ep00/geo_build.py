import json,csv,sys
from shapely import wkt
from shapely.geometry import shape,mapping
from shapely.ops import transform,unary_union
from pyproj import Transformer
csv.field_size_limit(10**9)
U=sys.argv[1]
tr=Transformer.from_crs(4326,32634,always_xy=True).transform
og=json.load(open(U+'/Srbija_geodata/lagani_slojevi_wgs84/opstine_i_gradske_opstine.geojson'))
print(og['features'][0]['properties'])
mun=[(f['properties'],transform(tr,shape(f['geometry'])).buffer(0)) for f in og['features']]
kos=transform(tr,shape(json.load(open('kosovo.json')))).buffer(0)
srb=transform(tr,shape(json.load(open(U+'/Srbija_geodata/lagani_slojevi_wgs84/republika_srbija.geojson'))['features'][0]['geometry'])).buffer(0)
def fit(geoms,W,H,pad):
    minx=min(g.bounds[0] for g in geoms);miny=min(g.bounds[1] for g in geoms);maxx=max(g.bounds[2] for g in geoms);maxy=max(g.bounds[3] for g in geoms)
    s=min((W-2*pad)/(maxx-minx),(H-2*pad)/(maxy-miny))
    ox=(W-(maxx-minx)*s)/2;oy=(H-(maxy-miny)*s)/2
    return lambda x,y:((x-minx)*s+ox,(maxy-y)*s+oy),s
def d(g,f,tol):
    g=g.simplify(tol,preserve_topology=True);out=''
    polys=[g] if g.geom_type=='Polygon' else list(g.geoms)
    for p in polys:
        for ring in [p.exterior]+list(p.interiors):
            pts=[f(x,y) for x,y in ring.coords]
            out+='M'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+'Z'
    return out
# Serbia
W,H=900,1180
f,s=fit([srb,kos],W,H,10)
knic=[g for p,g in mun if str(p.get('id'))=='70599'][0]
S={'w':W,'h':H,'mun':[d(g,f,250) for p,g in mun if str(p.get('id'))!='70599'],'kos':d(kos,f,250),'out':d(unary_union([srb.buffer(300),kos.buffer(300)]).buffer(-300),f,300),
   'knic':d(knic,f,100),'kc':f(*knic.centroid.coords[0]),'srbout':d(srb,f,300)}
# Knić
def rd(fn,col):
    return [(r,wkt.loads(r[col]).buffer(0)) for r in csv.DictReader(open(fn,encoding='utf-8'))]
nas=rd(U+'/_prenos/nas_knic.csv','wkt'); mz=rd(U+'/_prenos/mz_knic.csv','wkt'); vo=rd(U+'/_prenos/voda_knic.csv','geometry')
opk=unary_union([g for _,g in nas])
KW,KH=1000,1049
g2,s2=fit([opk],KW,KH,10)
K={'w':KW,'h':KH,'opstina':d(opk,g2,25),'jezero':d(vo[0][1],g2,15),
 'nas':[{'l':r['naselje_ime'],'d':d(g,g2,25),'c':g2(*g.representative_point().coords[0])} for r,g in nas],
 'mz':[{'l':r['mz_ime'],'d':d(g,g2,25),'c':g2(*g.representative_point().coords[0])} for r,g in mz]}
print(len(S['mun']),len(K['nas']),len(K['mz']),'area km2',opk.area/1e6, 'bbox ratio',(opk.bounds[2]-opk.bounds[0])/(opk.bounds[3]-opk.bounds[1]))
open('geo2.js','w').write('window.SRB2='+json.dumps(S,ensure_ascii=False)+';\nwindow.KN2='+json.dumps(K,ensure_ascii=False)+';')
