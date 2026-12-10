#!/usr/bin/env python3
"""Yol / parsel KSE ayırma (aynı eksen). Önce yol, sonra parsel.
- Yol kırmızısı, parselin bulunduğu bantta bölen şevi (parsel siyahı) izler:  yk' = clamp(ps, ys, yk)
- Parsel sıyırması, yolun sıyırma yaptığı yerde siyaha çıkar:                psr' = ps
Dosya biçimi korunur: değişmeyen satırlar bayt bayt aynı, yeni satırlar dosyanın kendi sütun düzeninde."""
import re, sys, json
EPS=1e-6
NUM=re.compile(r'-?\d+\.\d+')

class Kse:
    def __init__(s, path):
        s.path=path; raw=open(path,'rb').read()
        s.bom=raw.startswith(b'\xef\xbb\xbf'); txt=raw.decode('utf-8-sig')
        s.nl='\r\n' if '\r\n' in txt else '\n'
        s.lines=txt.split(s.nl)
        s.secs=[]  # [km, head_idx, [point line idx]]
        cur=None
        for i,l in enumerate(s.lines):
            p=l.split()
            if not p: continue
            if p[0]=='1' and len(p)>=3: cur=[p[2],i,[]]; s.secs.append(cur)
            elif p[0]=='0' and cur is not None and len(p)>=3: cur[2].append(i)
        s.tpl=next(s.lines[i] for sc in s.secs for i in sc[2])
        pl=[s.lines[i] for sc in s.secs for i in sc[2]]
        un=[l for l in pl if len(l.split())==3]; tg=[l for l in pl if len(l.split())>3]
        s.tail_un=re.search(r'(\s*)$',un[0]).group(1) if un else ''
        s.tail_tg=re.search(r'\d(\s+)\S+\s*$',tg[0]).group(1) if tg else ' '
    def pts(s,sec): 
        out=[]
        for i in sec[2]:
            p=s.lines[i].split(); out.append([float(p[1]),float(p[2]),p[3] if len(p)>3 else ''])
        return out
    def parts(s,km): return [s.pts(sc) for sc in s.secs if sc[0]==km]
    def fmt(s,x,z,tag):
        t=s.tpl; m=list(NUM.finditer(t))
        a,b=m[0],m[1]
        def put(v,mm): d=len(mm.group().split('.')[1]); return f'{v:.{d}f}'
        sx=put(x,a); sz=put(z,b)
        pre=t[:a.start()]; w1=a.end()-len(pre); w2=b.end()-a.end()
        tail=t[b.end():]; base=re.match(r'\s*',tail).group()
        return pre+sx.rjust(w1)+sz.rjust(w2)+(s.tail_tg+tag if tag else s.tail_un)
    def save(s,path):
        data=s.nl.join(s.lines).encode('utf-8')
        open(path,'wb').write((b'\xef\xbb\xbf' if s.bom else b'')+data)

def ev(parts,x):
    for P in parts:
        for (x0,z0,_),(x1,z1,_) in zip(P,P[1:]):
            if x0-EPS<=x<=x1+EPS:
                return z0 if abs(x1-x0)<EPS else z0+(z1-z0)*(x-x0)/(x1-x0)
    return None
def spans(parts): return [(P[0][0],P[-1][0]) for P in parts if len(P)>1]
def inter(A,B):
    o=[]
    for a0,a1 in A:
        for b0,b1 in B:
            lo,hi=max(a0,b0),min(a1,b1)
            if hi>lo+EPS: o.append((lo,hi))
    return o
def bps(*pl): return sorted({p[0] for parts in pl for P in parts for p in P})
def simplify(pts,tol=0.0005,keep=()):
    if len(pts)<3: return pts
    out=[pts[0]]
    for i in range(1,len(pts)-1):
        a=out[-1]; b=pts[i]; c=pts[i+1]
        if abs(c[0]-a[0])>EPS:
            zi=a[1]+(c[1]-a[1])*(b[0]-a[0])/(c[0]-a[0])
            if abs(zi-b[1])<tol and not b[2] and round(b[0],7) not in keep: continue
        out.append(b)
    out.append(pts[-1]); return out

def rebuild(K,sec,newpts):
    idx=sec[2]; first=idx[0]; last=idx[-1]
    old={}
    for i in idx:
        p=K.lines[i].split(); old[(round(float(p[1]),7),round(float(p[2]),7))]=K.lines[i]
    lines=[old.get((round(x,7),round(z,7))) or K.fmt(x,z,tag) for x,z,tag in newpts]
    K.lines[first:last+1]=lines
    return len(lines)-len(idx)

def process(F):
    ys,yk,ps,pk,ysr,psr=[Kse(F[k]) for k in ('ys','yk','ps','pk','ysr','psr')]
    rep=[]
    # A) yol kırmızısı
    shift=0
    for sc in list(yk.secs):
        pass
    for K,fn in ((yk,'yk'),(psr,'psr')):
        delta=0
        for sc in K.secs:
            sc[1]+=delta; sc[2]=[i+delta for i in sc[2]]
            km=sc[0]; P=K.pts(sc)
            if fn=='yk':
                S=ps.parts(km); Q=pk.parts(km); G=ys.parts(km)
                if not S or not Q or not G: continue
                zone=inter(inter([(P[0][0],P[-1][0])],spans(S)),spans(Q))
                f=lambda x,z: (lambda g,d: z if g is None or d is None else min(max(d,min(g,z)),max(g,z)))(ev(G,x),ev(S,x))
                extra=[S,G,[P]]
            else:
                S=ps.parts(km); RS=ysr.parts(km); RG=ys.parts(km)
                if not S or not RS or not RG: continue
                zone=inter([(P[0][0],P[-1][0])],inter(spans(RS),spans(RG)))
                def f(x,z,S=S,RS=RS,RG=RG):
                    g=ev(RG,x); r=ev(RS,x); d=ev(S,x)
                    if g is None or r is None or d is None: return z
                    return d if g-r>0.005 else z
                extra=[S,RS,RG,[P]]
            if not zone: continue
            xs=sorted(set([p[0] for p in P]+[x for x in bps(*extra) if any(a-EPS<=x<=b+EPS for a,b in zone)]+[v for a,b in zone for v in (a,b)]))
            # crossings: refine each interval by bisection where clamp switches
            dense=[]
            for a,b in zip(xs,xs[1:]):
                dense.append(a)
                n=max(1,int((b-a)/0.05))
                if n>1 and any(a<hi and b>lo for lo,hi in zone):
                    for k in range(1,n): dense.append(a+(b-a)*k/n)
            dense.append(xs[-1])
            inz=lambda x: any(lo-EPS<=x<=hi+EPS for lo,hi in zone)
            ox={round(p[0],7) for p in P}
            newp=[[p[0],(f(p[0],p[1]) if inz(p[0]) else p[1]),p[2],0] for p in P]
            for x in dense:
                if round(x,7) in ox or not inz(x): continue
                z=ev([P],x)
                if z is None: continue
                newp.append([x,f(x,z),'',1])
            newp.sort(key=lambda q:(q[0],q[3]))
            # stable: originals keep relative order
            newp=[q[:3] for q in newp]
            newp=simplify(newp,keep={round(p[0],7) for p in P})
            changed=any(abs((ev([P],q[0]) or q[1])-q[1])>0.0005 for q in newp)
            if not changed: continue
            # keep tags on ends
            newp[0][2]=P[0][2]; newp[-1][2]=P[-1][2]
            d=rebuild(K,sc,newp); 
            sc[2]=list(range(sc[2][0],sc[2][0]+len(newp)))
            delta+=d
            rep.append((fn,km))
    return dict(ys=ys,yk=yk,ps=ps,pk=pk,ysr=ysr,psr=psr),rep

def areas(top,bot,sr,km):
    """kazı: sıyırma tabanı üstü kırmızı altı; dolgu: kırmızı sıyırma üstü; sıyırma: siyah-sıyırma (kırmızının bulunduğu yerde)"""
    T=top.parts(km); R=bot.parts(km); S=sr.parts(km)
    if not T or not R or not S: return (0,0,0)
    zone=inter(inter(spans(T),spans(R)),spans(S))
    K=D=SS=0
    for lo,hi in zone:
        xs=sorted(set([lo,hi]+[x for x in bps(T,R,S) if lo<x<hi]))
        for a,b in zip(xs,xs[1:]):
            n=max(2,int((b-a)/0.02)); h=(b-a)/n
            for k in range(n):
                x=a+h*(k+0.5); g=ev(T,x); r=ev(R,x); s=ev(S,x)
                if None in (g,r,s): continue
                s=min(s,g)
                if r<s: K+=(s-r)*h
                else: D+=(r-s)*h
                SS+=(g-s)*h
    return (K,D,SS)

def volumes(top,bot,sr):
    kms=sorted({sc[0] for sc in top.secs},key=float)
    A=[(float(k),)+tuple(round(v,2) for v in areas(top,bot,sr,k)) for k in kms]
    V=[0,0,0]
    for a,b in zip(A,A[1:]):
        L=b[0]-a[0]
        for j in range(3): V[j]+=(a[j+1]+b[j+1])/2*L
    return A,V

def toe_from_ground(ps,G,km,side):
    """Şev dibi: parsel siyahının (yol proje şevi) araziden ayrıldığı nokta; yol tarafına doğru ilk |ps-zemin|>2 cm."""
    S=ps.parts(km); Z=G.parts(km)
    if not S or not Z: return None
    xs=bps(S,Z); xs=[x for x in xs if ev(S,x) is not None and ev(Z,x) is not None]
    if not xs: return None
    xs=sorted(xs, reverse=(side<0))
    prev=None
    for x in xs:
        if abs(ev(S,x)-ev(Z,x))>0.02:
            return prev if prev is not None else x
        prev=x
    return None

def sevdibi_mode(psr,ps,toes,side):
    """Farklı eksen: şev dibinden yol tarafında parsel sıyırması siyahı (parsel siyahı) izler."""
    rep=[]; delta=0
    for sc in psr.secs:
        sc[1]+=delta; sc[2]=[i+delta for i in sc[2]]
        km=sc[0]; t=toes.get(km)
        if t is None: continue
        P=psr.pts(sc); S=ps.parts(km)
        if not S: continue
        lo,hi=(t,1e9) if side>0 else (-1e9,t)
        zone=inter([(P[0][0],P[-1][0])],[(lo,hi)])
        if not zone: continue
        inz=lambda x: any(a-EPS<=x<=b+EPS for a,b in zone)
        ox={round(p[0],7) for p in P}
        newp=[[p[0],(ev(S,p[0]) if inz(p[0]) and ev(S,p[0]) is not None else p[1]),p[2]] for p in P]
        for x in [t]+[x for x in bps(S) if inz(x)]:
            if round(x,7) in ox or not (P[0][0]<x<P[-1][0]): continue
            z=ev(S,x) if inz(x) else ev([P],x)
            if x==t: newp.append([x-1e-4,ev([P],x-1e-4) if side>0 else ev(S,x-1e-4),''])
            if z is not None: newp.append([x,z,''])
        newp.sort(key=lambda q:q[0])
        if not any(abs(q[1]-(ev([P],q[0]) or q[1]))>0.0005 for q in newp): continue
        newp[0][2]=P[0][2]; newp[-1][2]=P[-1][2]
        delta+=rebuild(psr,sc,newp); sc[2]=list(range(sc[2][0],sc[2][0]+len(newp))); rep.append(km)
    return rep

if __name__=='__main__':
    import argparse,os
    ap=argparse.ArgumentParser(description='Yol / parsel KSE ayırma')
    ap.add_argument('--yol-siyah');ap.add_argument('--yol-kirmizi');ap.add_argument('--yol-siyirma')
    ap.add_argument('--parsel-siyah',required=True);ap.add_argument('--parsel-kirmizi',required=True);ap.add_argument('--parsel-siyirma',required=True)
    ap.add_argument('--zemin',help='farklı eksen: parsel ekseninde ham arazi KSE (şev dibi otomatik)')
    ap.add_argument('--sevdibi',help='farklı eksen: "KM;ofset" satırları (elle işaretlenen şev dibi)')
    ap.add_argument('--yol-tarafi',choices=['sag','sol'],default='sag')
    ap.add_argument('--cikis',default='ayrilmis')
    a=ap.parse_args(); os.makedirs(a.cikis,exist_ok=True)
    nm=lambda p: os.path.basename(p).split('-',1)[1] if re.match(r'^[0-9a-f]{8}-',os.path.basename(p)) else os.path.basename(p)
    if a.yol_siyah:
        F=dict(ys=a.yol_siyah,yk=a.yol_kirmizi,ysr=a.yol_siyirma,ps=a.parsel_siyah,pk=a.parsel_kirmizi,psr=a.parsel_siyirma)
        O={k:Kse(v) for k,v in F.items()}
        V0=[volumes(O['ys'],O['yk'],O['ysr'])[1],volumes(O['ps'],O['pk'],O['psr'])[1]]
        K,rep=process(F); V1=[volumes(K['ys'],K['yk'],K['ysr'])[1],volumes(K['ps'],K['pk'],K['psr'])[1]]
        for k in ('yk','psr'): K[k].save(os.path.join(a.cikis,nm(F[k])))
        for n,v0,v1 in (('YOL',V0[0],V1[0]),('PARSEL',V0[1],V1[1])):
            print(f'{n:7s} önce  K {v0[0]:10.2f} D {v0[1]:10.2f} S {v0[2]:9.2f}\n{"":7s} sonra K {v1[0]:10.2f} D {v1[1]:10.2f} S {v1[2]:9.2f}')
        print('değişen kesit:',len(rep))
    else:
        ps=Kse(a.parsel_siyah);pk=Kse(a.parsel_kirmizi);psr=Kse(a.parsel_siyirma);side=1 if a.yol_tarafi=='sag' else -1
        V0=volumes(ps,pk,psr)[1]
        if a.sevdibi:
            toes={}
            for l in open(a.sevdibi,encoding='utf-8'):
                p=re.split(r'[;,\t ]+',l.strip())
                if len(p)>=2:
                    try: toes['%.3f'%float(p[0])]=float(p[1].replace(',','.'))
                    except: pass
        else:
            G=Kse(a.zemin); toes={sc[0]:toe_from_ground(ps,G,sc[0],side) for sc in ps.secs}
            toes={k:v for k,v in toes.items() if v is not None}
        rep=sevdibi_mode(psr,ps,toes,side); V1=volumes(ps,pk,psr)[1]
        psr.save(os.path.join(a.cikis,nm(a.parsel_siyirma)))
        with open(os.path.join(a.cikis,'sev_dibi.txt'),'w',encoding='utf-8') as f:
            for k in sorted(toes,key=float): f.write(f'{k};{toes[k]:.3f}\n')
        print(f'PARSEL önce  K {V0[0]:10.2f} D {V0[1]:10.2f} S {V0[2]:9.2f}\n       sonra K {V1[0]:10.2f} D {V1[1]:10.2f} S {V1[2]:9.2f}\nşev dibi bulunan kesit: {len(toes)}  değişen: {len(rep)}')
