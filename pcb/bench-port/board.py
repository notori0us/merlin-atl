import pcbnew, sx, sys, heapq, math
NET=sys.argv[1]; OUT=sys.argv[2]
G=2.54; P=1.27
W,H=50*G,40*G                       # board size
mm=pcbnew.FromMM; V=lambda x,y: pcbnew.VECTOR2I(mm(x),mm(y))
# ---- placement: ref -> (x,y in units of 2.54, rotation)
PL={'J12':(3,5,0),'A1':(5,5,0),'J7':(14,5,0),
 'U1':(18,4,0),'R1':(23,4,0),'R2':(23,5.5,0),'R3':(23,7,0),'R4':(23,8.5,0),'R5':(23,10,0),'R6':(23,11.5,0),'JP1':(29,5,0),'JP2':(29,9,0),'C2':(23,13.5,0),
 'U4':(18,17,0),'R7':(23,16.5,0),'R8':(23,18,0),'R9':(23,19.5,0),'JP3':(29,15,0),'JP4':(29,18.5,0),'C5':(18,21.5,0),
 'U2':(38,3,0),'C3':(43,4,0),
 'R20':(33,8.5,0),'R21':(33,10,0),'R22':(33,11.5,0),'R23':(33,13,0),'R24':(33,14.5,0),'R40':(33,16,0),
 'R25':(40,8.5,0),'R26':(40,10,0),'R27':(40,11.5,0),'R28':(40,13,0),'R29':(40,14.5,0),
 'R30':(33,18.5,0),'R31':(33,20,0),'R32':(33,21.5,0),'R33':(33,23,0),'R34':(33,24.5,0),'R41':(33,26,0),
 'R35':(40,18.5,0),'R36':(40,20,0),'R37':(40,21.5,0),'R38':(40,23,0),'R39':(40,24.5,0),
 'R10':(23,23,0),'R11':(23,24.5,0),'JP5':(29,23,0),'R12':(23,26.5,0),'R13':(23,28,0),'JP6':(29,26.5,0),'C1':(24,30,0),'JP7':(29,29.5,0),
 'R14':(33,28,0),'R15':(33,29.5,0),'J5':(31,29,0),
 'J1':(35,34.5,0),'J3':(43,36,0),'D2':(41,31,0),'R17':(41,29.5,0),'LED2':(44,27.5,0),
 'J4':(23,37,0),'J11':(18,29,0),'J8':(14,27,0),
 'SW2':(5,27,0),'C4':(10,27,0),'R16':(8,30.5,0),'LED1':(9,33,0),'J6':(3,32,0),'J10':(5.5,32,0),'J9':(47,9,0),
 'H1':(1.5,1.5,0),'H2':(48.5,1.5,0),'H3':(1.5,38.5,0),'H4':(48.5,38.5,0)}
HV=(39.5*G,26.5*G,W,H)
t=sx.parse(open(NET).read())
comps={}
for c in sx.get(t,'components')[1:]:
    comps[sx.get(c,'ref')[1].strip('"')]=(sx.get(c,'value')[1].strip('"'),sx.get(c,'footprint')[1].strip('"'))
padnet={}
for n in sx.get(t,'nets')[1:]:
    name=sx.get(n,'name')[1].strip('"').lstrip('/')
    if name.startswith('unconnected'): continue
    for x in n:
        if isinstance(x,list) and x[0]=='node':
            padnet[(sx.get(x,'ref')[1].strip('"'),sx.get(x,'pin')[1].strip('"'))]=name
b=pcbnew.BOARD()
nets={}
def net(name):
    if name not in nets:
        ni=pcbnew.NETINFO_ITEM(b,name); b.Add(ni); nets[name]=ni
    return nets[name]
pads=[]   # (net or None, x,y,hx,hy)
for ref,(val,fpid) in comps.items():
    if ref.startswith('#'): continue
    lib,name=fpid.split(':'); fp=pcbnew.FootprintLoad(f'/usr/share/kicad/footprints/{lib}.pretty',name)
    fp.SetFPID(pcbnew.LIB_ID(lib,name)); fp.SetReference(ref); fp.SetValue(val)
    x,y,r=PL[ref]; fp.SetPosition(V(x*G,y*G)); fp.SetOrientationDegrees(r); b.Add(fp)
    for p in fp.Pads():
        nn=padnet.get((ref,p.GetNumber()))
        if nn: p.SetNet(net(nn))
        bb=p.GetBoundingBox()
        pads.append((nn, pcbnew.ToMM(p.GetPosition().x),pcbnew.ToMM(p.GetPosition().y),pcbnew.ToMM(bb.GetWidth())/2,pcbnew.ToMM(bb.GetHeight())/2, p.GetAttribute()==pcbnew.PAD_ATTRIB_NPTH))
assert set(PL)==set(r for r in comps if not r.startswith('#')), set(PL)^set(comps)
# ---- grid
NX,NY=int(W/P)+1,int(H/P)+1
FREE,BLK=None,-1
own=[[[FREE]*NY for _ in range(NX)] for _ in (0,1)]
viaok=[[True]*NY for _ in range(NX)]
n48cost=[[0]*NY for _ in range(NX)]
center={}   # (i,j)->net
def rdist(cx,cy,x,y,hx,hy): return math.hypot(max(abs(cx-x)-hx,0),max(abs(cy-y)-hy,0))
def claim(l,i,j,n):
    o=own[l][i][j]
    if o is FREE: own[l][i][j]=n
    elif o!=n: own[l][i][j]=BLK
for i in range(NX):
    for j in range(NY):
        if i<2 or j<2 or i>NX-3 or j>NY-3:
            own[0][i][j]=own[1][i][j]=BLK; viaok[i][j]=False
for fp in b.GetFootprints():
    for z in fp.Zones():
        if z.GetIsRuleArea() and z.GetDoNotAllowTracks():
            bb=z.GetBoundingBox(); x0,y0,x1,y1=[pcbnew.ToMM(v) for v in (bb.GetLeft(),bb.GetTop(),bb.GetRight(),bb.GetBottom())]
            for i in range(NX):
                for j in range(NY):
                    if x0-0.4<i*P<x1+0.4 and y0-0.4<j*P<y1+0.4: own[0][i][j]=own[1][i][j]=BLK; viaok[i][j]=False
for (n,x,y,hx,hy,npth) in pads:
    m=0.75 if npth else 0.42
    R=int((max(hx,hy)+3)/P)+1; ci,cj=round(x/P),round(y/P)
    for i in range(max(0,ci-R),min(NX,ci+R+1)):
        for j in range(max(0,cj-R),min(NY,cj+R+1)):
            d=rdist(i*P,j*P,x,y,hx,hy)
            if d<m:
                for l in (0,1): claim(l,i,j,n if n else BLK)
            elif n=='N48' and d<2.15:
                for l in (0,1):
                    if own[l][i][j] is FREE: own[l][i][j]='N48~'
            if d<0.68: viaok[i][j]=False
            if n!='N48':
                if d<0.7: n48cost[i][j]=1e6
                elif d<2.1: n48cost[i][j]=max(n48cost[i][j],25)
    if n:
        assert center.get((ci,cj),n)==n,(ci,cj,n); center[(ci,cj)]=n
for (ci,cj),n in center.items():
    own[0][ci][cj]=own[1][ci][cj]=n
segs=[]; vias=[]
def usable(l,i,j,n):
    o=own[l][i][j]
    return o is FREE or o==n or (n=='N48' and o=='N48~')
def route(n,width):
    cells=[(round(x/P),round(y/P)) for (nn,x,y,hx,hy,_) in pads if nn==n]
    cells=list(dict.fromkeys(cells))
    tree={(l,)+cells[0] for l in (0,1)}; todo=set(cells[1:]); fails=0
    while todo:
        dist={s:0 for s in tree}; prev={}; pq=[(0,s) for s in tree]; heapq.heapify(pq); hit=None
        while pq:
            d,s=heapq.heappop(pq)
            if d>dist.get(s,1e9): continue
            l,i,j=s
            if (i,j) in todo: hit=s; break
            for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
                a,c=i+di,j+dj
                if not(0<=a<NX and 0<=c<NY) or not usable(l,a,c,n): continue
                if n=='N48' and c*P<HVY and JX-6<a*P<JX+14: continue
                cost=1.0 if ((l==0)==(di==0)) else 2.2
                if own[l][a][c] is FREE and any(own[l][a+e][c+f] not in (FREE,n,BLK) for e,f in ((1,0),(-1,0),(0,1),(0,-1)) if 0<=a+e<NX and 0<=c+f<NY): cost+=0.6
                if n=='N48': cost+=n48cost[a][c]
                if cost>1e5: continue
                t2=(l,a,c)
                if d+cost<dist.get(t2,1e9): dist[t2]=d+cost; prev[t2]=s; heapq.heappush(pq,(d+cost,t2))
            o=(1-l,i,j)
            if n!='N48' and usable(1-l,i,j,n):
                isc=center.get((i,j))==n
                if isc or (viaok[i][j] and own[0][i][j] is FREE and own[1][i][j] is FREE):
                    cost=0 if isc else 8
                    if d+cost<dist.get(o,1e9): dist[o]=d+cost; prev[o]=s; heapq.heappush(pq,(d+cost,o))
        if not hit:
            fails+=len(todo); print('FAIL',n,[(round(i*P,1),round(j*P,1)) for i,j in todo]); break
        s=hit; path=[s]
        while s in prev: s=prev[s]; path.append(s)
        for a,c2 in zip(path,path[1:]):
            if a[0]!=c2[0]:
                if center.get((a[1],a[2]))!=n: vias.append((n,a[1],a[2]))
            else: segs.append((n,a[0],a[1],a[2],c2[1],c2[2],width))
        for (l,i,j) in path:
            own[l][i][j]=n; tree.add((l,i,j))
            if center.get((i,j))==n: tree.add((1-l,i,j))
            if n=='N48':
                for e in range(-2,3):
                    for f in range(-2,3):
                        if 0<=i+e<NX and 0<=j+f<NY and own[l][i+e][j+f] is FREE: own[l][i+e][j+f]='N48~'
        for (n2,i,j) in vias:
            if n2==n: own[0][i][j]=own[1][i][j]=n
        todo.discard((hit[1],hit[2]))
        tree.add((0,hit[1],hit[2])); tree.add((1,hit[1],hit[2]))
    return fails
HVY=PL['J1'][1]*G-0.1; JX=PL['J1'][0]*G
order=['N48','W1','W2']+sorted([n for n in nets if n not in('N48','W1','W2','GND','5V','3V3')],key=lambda n:sum(1 for p in pads if p[0]==n))+['3V3','5V','GND']
fails=sum(route(n,0.5 if n=='N48' else 0.3) for n in order)
print('nets',len(order),'segments',len(segs),'vias',len(vias),'unrouted pads',fails)
# ---- emit tracks (merge collinear)
LAY=(pcbnew.F_Cu,pcbnew.B_Cu)
def track(n,l,x1,y1,x2,y2,w):
    t_=pcbnew.PCB_TRACK(b); t_.SetStart(V(x1,y1)); t_.SetEnd(V(x2,y2)); t_.SetWidth(mm(w)); t_.SetLayer(LAY[l]); t_.SetNet(nets[n]); b.Add(t_)
from collections import defaultdict
adj=defaultdict(set)
for (n,l,i,j,a,c,w) in segs: adj[(n,l,w)].add(tuple(sorted(((i,j),(a,c)))))
for (n,l,w),es in adj.items():
    es=set(es)
    while es:
        (p,q)=es.pop(); d=(q[0]-p[0],q[1]-p[1])
        while ((q,(q[0]+d[0],q[1]+d[1])) in es): es.remove((q,(q[0]+d[0],q[1]+d[1]))); q=(q[0]+d[0],q[1]+d[1])
        while (((p[0]-d[0],p[1]-d[1]),p) in es): es.remove(((p[0]-d[0],p[1]-d[1]),p)); p=(p[0]-d[0],p[1]-d[1])
        track(n,l,p[0]*P,p[1]*P,q[0]*P,q[1]*P,w)
for (n,x,y,hx,hy,npth) in pads:          # stubs for off-grid pads
    if n and (abs(x-round(x/P)*P)>0.01 or abs(y-round(y/P)*P)>0.01):
        for l in (0,1): track(n,l,round(x/P)*P,round(y/P)*P,x,y,0.3)
for (n,i,j) in vias:
    v=pcbnew.PCB_VIA(b); v.SetPosition(V(i*P,j*P)); v.SetWidth(pcbnew.F_Cu,mm(0.8)); v.SetDrill(mm(0.4)); v.SetNet(nets[n]); v.SetLayerPair(pcbnew.F_Cu,pcbnew.B_Cu); b.Add(v)
# ---- outline, zones, keepout, silk
e=pcbnew.PCB_SHAPE(b); e.SetShape(pcbnew.SHAPE_T_RECT); e.SetStart(V(0,0)); e.SetEnd(V(W,H)); e.SetLayer(pcbnew.Edge_Cuts); e.SetWidth(mm(0.1)); b.Add(e)
def poly(z,pts):
    o=z.Outline(); o.NewOutline()
    for x,y in pts: o.Append(mm(x),mm(y))
for l in LAY:
    z=pcbnew.ZONE(b); z.SetLayer(l); z.SetNet(nets['GND']); z.SetLocalClearance(mm(0.4)); z.SetMinThickness(mm(0.25)); z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
    poly(z,[(0,0),(W,0),(W,H),(0,H)]); b.Add(z)
k=pcbnew.ZONE(b); k.SetIsRuleArea(True); k.SetDoNotAllowZoneFills(True); k.SetDoNotAllowTracks(False); k.SetDoNotAllowVias(False); k.SetDoNotAllowPads(False); k.SetDoNotAllowFootprints(False)
ls=pcbnew.LSET(); ls.AddLayer(pcbnew.F_Cu); ls.AddLayer(pcbnew.B_Cu); k.SetLayerSet(ls)
jx=PL['J1'][0]*G
poly(k,[(HV[0],HV[1]),(HV[2],HV[1]),(HV[2],HV[3]),(jx-5,HV[3]),(jx-5,HVY-0.5),(HV[0],HVY-0.5)]); b.Add(k)
def silk(s,x,y,size=1.0,layer=pcbnew.F_SilkS):
    t_=pcbnew.PCB_TEXT(b); t_.SetText(s); t_.SetPosition(V(x,y)); t_.SetLayer(layer); t_.SetTextSize(pcbnew.VECTOR2I(mm(size),mm(size))); t_.SetTextThickness(mm(size*0.15)); t_.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT); b.Add(t_)
for s_,x,y,*r in [('MERLIN bench station port   draft 1   2026-12-10',3,39.2,1.2),('-48V',44.3,38.6,1.4),('+ (pin 6)',40.2,38.6,1.0),
  ('DRIVER 1  JP1+JP2',22,2.9),('DRIVER 2  JP3+JP4  never both',18,15.6),('RECEIVE',33,7.4),('PAIR',24.5,22),
  ('term',30,23.5,0.8),('dummy',30,27,0.8),('C1',30,30,0.8),('AUDIO 4 5 7 8',15,37),
  ('UART',1.2,30.4,0.8),('5V 3V3 G G',4.6,36.2,0.7),('LOGIC',15,26),('RX',46.6,7.6,0.8),('W1 G W2 G',29.4,33,0.7),('RESET',5,25.4),('AUD',18.8,29.4)]:
    silk(s_,x*G,y*G,*(r or [1.0]))
print('keepout flags',k.GetDoNotAllowTracks(),k.GetDoNotAllowVias(),k.GetDoNotAllowPads(),k.GetDoNotAllowFootprints(),k.GetDoNotAllowZoneFills())
for fp in b.GetFootprints():
    r=fp.GetReference(); v=fp.GetValue().split()[0]
    if r[0] in 'RCD' and not r.startswith('C4'):
        fp.Reference().SetVisible(False)
        ps=[p.GetPosition() for p in fp.Pads()]; cx=(ps[0].x+ps[1].x)/2; cy=ps[0].y-(mm(2.1) if r[0]=='C' else 0)
        t_=pcbnew.PCB_TEXT(b); t_.SetText(f'{r} {v}'); t_.SetPosition(pcbnew.VECTOR2I(int(cx),int(cy))); t_.SetLayer(pcbnew.F_SilkS)
        t_.SetTextSize(pcbnew.VECTOR2I(mm(0.8),mm(0.8))); t_.SetTextThickness(mm(0.12)); b.Add(t_)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
# report: closest foreign copper to N48 tracks on the same layer
best=[]
tr=[t_ for t_ in b.GetTracks()]
for a in tr:
    if a.GetNetname()!='N48' or a.Type()==pcbnew.PCB_VIA_T: continue
    sa=pcbnew.SEG(a.GetStart(),a.GetEnd())
    for o in tr:
        if o.GetNetname()=='N48': continue
        if o.Type()==pcbnew.PCB_VIA_T: d=sa.Distance(o.GetPosition())-o.GetWidth(pcbnew.F_Cu)/2
        elif o.GetLayer()!=a.GetLayer(): continue
        else: d=sa.Distance(pcbnew.SEG(o.GetStart(),o.GetEnd()))-o.GetWidth()/2
        best.append((pcbnew.ToMM(d-a.GetWidth()/2),'track '+o.GetNetname()))
    for fp in b.GetFootprints():
        for p in fp.Pads():
            if p.GetNetname()=='N48': continue
            d=sa.Distance(p.GetPosition())-max(p.GetSize().x,p.GetSize().y)/2-a.GetWidth()/2
            best.append((pcbnew.ToMM(d),f'pad {fp.GetReference()}.{p.GetNumber()} {p.GetNetname()}'))
best.sort(); seen=set()
print('closest copper to N48 tracks:')
for d,w in best:
    if w not in seen and len(seen)<8: seen.add(w); print(f'  {d:.2f} mm  {w}')
pcbnew.SaveBoard(OUT,b)
