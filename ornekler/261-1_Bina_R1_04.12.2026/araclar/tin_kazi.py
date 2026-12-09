import json,os,sys,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
d=json.load(open(os.path.join(HERE,'261-1-kaynak-geometri.json')))
O=(563619.401,4586100.117); ux,uy=0.8163120567382491,-0.5775886524389399; vx,vy=-uy,ux
def loc(x,y): dx,dy=x-O[0],y-O[1]; return dx*ux+dy*uy, dx*vx+dy*vy
g=0.1; V0,V1,U0,U1=-125,40,-25,25
nv=int((V1-V0)/g); nu=int((U1-U0)/g)
vc=V0+(np.arange(nv)+.5)*g; uc=U0+(np.arange(nu)+.5)*g
VV,UU=np.meshgrid(vc,uc)   # [u,v]
def raster(faces):
    Z=np.full(VV.shape,np.nan)
    for t in faces:
        P=[loc(t[0],t[1])+(t[2],),loc(t[3],t[4])+(t[5],),loc(t[6],t[7])+(t[8],)]
        us=[p[0] for p in P]; vs=[p[1] for p in P]
        i0=max(0,int((min(us)-U0)/g)); i1=min(nu-1,int((max(us)-U0)/g)+1); j0=max(0,int((min(vs)-V0)/g)); j1=min(nv-1,int((max(vs)-V0)/g)+1)
        if i0>i1 or j0>j1: continue
        u=UU[i0:i1+1,j0:j1+1]; v=VV[i0:i1+1,j0:j1+1]
        (a1,b1,z1),(a2,b2,z2),(a3,b3,z3)=P
        den=(b2-b3)*(a1-a3)+(a3-a2)*(b1-b3)
        if abs(den)<1e-12: continue
        l1=((b2-b3)*(u-a3)+(a3-a2)*(v-b3))/den; l2=((b3-b1)*(u-a3)+(a1-a3)*(v-b3))/den; l3=1-l1-l2
        m=(l1>=-1e-9)&(l2>=-1e-9)&(l3>=-1e-9)
        sub=Z[i0:i1+1,j0:j1+1]; sub[m]=(l1*z1+l2*z2+l3*z3)[m]
    return Z
G=raster(d["faces"]["SİYAH_UCGEN_ARAZİ"] if "SİYAH_UCGEN_ARAZİ" in d.get("faces",{}) else next(v for k,v in d["faces"].items() if "SIYAH" in k.upper() or "ARAZ" in k.upper()))
# binalar: (ad, u0,u1, v0,v1, taban)
B={'KT2-319':(0,14.1,10.8,21.65,910.05),'KT2-315/316':(0,14.1,-32.2,-10.8,911.25),'KT2-311/312':(0,14.1,-75.2,-53.8,912.45),
   'KT2-307/308':(0,14.1,-118.2,-96.8,913.75),'KT2-317/318':(0,14.1,-10.7,10.7,910.65),'KT1-304':(-14.2,-0.1,10.8,21.65,910.55)}
ORDER=['KT2-319','KT2-315/316','KT2-311/312','KT2-307/308','KT2-317/318','KT1-304']
def design(b,pay=0.6):
    u0,u1,v0,v1,Bk=B[b]
    du=np.maximum(0,np.maximum((u0-pay)-UU,UU-(u1+pay))); dv=np.maximum(0,np.maximum((v0-pay)-VV,VV-(v1+pay)))
    return Bk+np.maximum(du,dv)          # 1/1 şev, köşede piramit (dikdörtgen üst)
def foot(b):
    u0,u1,v0,v1,_=B[b]; return (UU>=u0)&(UU<=u1)&(VV>=v0)&(VV<=v1)
def run(seq=True,protect=True):
    S=G.copy(); built=np.zeros(S.shape,bool); out={}
    for b in ORDER:
        Dz=design(b); m=~np.isnan(S)
        if protect: m&=~built
        cut=np.where(m&(S>Dz),S-Dz,0)
        out[b]=cut.sum()*g*g
        if seq: S=np.where(cut>0,Dz,S)
        built|=foot(b)
    return out
# Kullanım: python3 tin_kazi.py ["AD" u0 u1 v0v v1 taban] ...  (yerel eksen; mevcut sıranın sonuna eklenir)
# Örnek (sıradaki kazı KT2-309/310): python3 tin_kazi.py "KT2-309/310" 0 14.1 -96.7 -75.3 912.95
a=sys.argv[1:]
while len(a)>=6:
    B[a[0]]=tuple(map(float,a[1:6])); ORDER.append(a[0]); a=a[6:]
r1=run(); r0=run(seq=False,protect=False)
print('Bina          mükerrersiz  tek başına  (m³, 0,10 m ızgara; 0,60 pay + 1/1 şev; önceki kazılar ve temeller korunur)')
for b in ORDER: print(f'{b:12} {r1[b]:11.2f} {r0[b]:11.2f}')
