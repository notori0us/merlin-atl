import pcbnew, sx, sys, heapq, math, os
BCOST=float(os.environ.get('BCOST','6'))   # cost of a step on the bottom layer against 1 on top
from collections import defaultdict
NET=sys.argv[1]; OUT=sys.argv[2]
G=2.54; P=1.27
W,H=50*G,40*G                       # board size
REV='draft 2   2026-12-10'
mm=pcbnew.FromMM; V=lambda x,y: pcbnew.VECTOR2I(mm(x),mm(y))
# ---- placement: ref -> (x,y in units of 2.54, rotation). Resistor rows are 2 units apart.
XU,Y0=38,10.5                       # U2 pin 1; its resistors sit left (U2a) and right (U2b) of it
XL,XR=XU-2,XU+5
PL={'J12':(3,5,0),'A1':(5,5,0),'J7':(14,5,0),'C4':(13,3,0),
 'U1':(18,4,0),'C2':(21,2.5,0),'R1':(23,4,0),'R2':(23,6,0),'R3':(23,8,0),'R4':(23,10,0),'R5':(23,12,0),'R6':(23,14,0),
 'JP1':(29,15,0),'JP2':(30.5,15,0),
 'U4':(18,19,0),'C5':(21,17.5,0),'R8':(23,19,0),'R7':(23,21,0),'R9':(23,23,0),
 'R10':(23,25.5,0),'R11':(23,27.5,0),'JP5':(29,25.5,0),'R12':(23,29.5,0),'R13':(23,31.5,0),'JP6':(29,29.5,0),'C1':(24,33.5,0),'JP7':(29,32.5,0),
 'U2':(XU,Y0,0),'C3':(XU+3,Y0-1.5,0),'J9':(XU+1.5,Y0+6,0),
 'R25':(XL-4,Y0+.5,0),'R26':(XL,Y0-1.5,180),'R27':(XL,Y0-3.5,180),'R28':(XL,Y0-5.5,180),'R29':(XL-4,Y0-7.5,0),
 'R20':(XL-4,Y0+2.5,0),'R21':(XL,Y0+4.5,180),'R22':(XL,Y0+6.5,180),'R23':(XL,Y0+8.5,180),'R24':(XL-4,Y0+10.5,0),'R40':(XL-4,Y0+12.5,0),
 'R35':(XR+4,Y0+1.5,180),'R36':(XR,Y0-.5,0),'R37':(XR,Y0-2.5,0),'R38':(XR,Y0-4.5,0),'R39':(XR+4,Y0-6.5,180),
 'R30':(XR+4,Y0+3.5,180),'R31':(XR,Y0+5.5,0),'R32':(XR,Y0+7.5,0),'R33':(XR,Y0+9.5,0),'R34':(XR+4,Y0+11.5,180),'R41':(XR+4,Y0+13.5,180),
 'J5':(33.5,25.5,0),'R14':(39.5,25.5,180),'R15':(39.5,27.5,180),
 'J1':(35,34.5,0),'J3':(43,36,0),'D2':(41,32,0),'R17':(41,30,0),'LED2':(41,27.5,0),
 'J4':(23,37,0),'J11':(19,30,0),'J8':(14,27,0),
 'SW2':(5,27,0),'R16':(8,30,0),'LED1':(9,33,0),'J6':(3,31,0),'J10':(6,33,0),
 'H1':(2,2,0),'H2':(48,2,0),'H3':(2,38,0),'H4':(48,38,0)}
# ---- the feed corner is drawn by hand, top layer only: net, width, points in mm
MAN=[('GND',1.5,[(109.22,91.44),(109.22,81.28),(95.25,81.28)]),   # J3 "+" -> D2 cathode -> above jack pin 6
     ('GND',0.8,[(95.25,81.28),(95.25,85.09)]),                   # down into jack pin 6
     ('GND',0.8,[(106.68,69.85),(106.68,81.28)]),                 # LED2 anode
     ('N48',1.0,[(114.30,76.20),(114.30,97.79),(91.44,97.79),(91.44,87.63)]),  # R17 -> D2 anode -> J3 "-48" -> jack pin 3
     ('LED2_K',0.5,[(104.14,69.85),(104.14,76.20)])]
MANNETS={'N48','LED2_K'}            # routed only by hand
KEEP=[(84.6,83),(102.6,83),(102.6,66.5),(W,66.5),(W,H),(84.6,H)]          # no ground pour in here
HOLE_R=3.3                          # no copper within this radius of a mounting hole centre
WIDTH={'W1':0.4,'W2':0.4,'5V':0.8,'3V3':0.8}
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
pads=[]   # (net or None, x,y,hx,hy,npth)
padpos={}
for ref,(val,fpid) in comps.items():
    if ref.startswith('#'): continue
    lib,name=fpid.split(':'); fp=pcbnew.FootprintLoad(f'/usr/share/kicad/footprints/{lib}.pretty',name)
    fp.SetFPID(pcbnew.LIB_ID(lib,name)); fp.SetReference(ref); fp.SetValue(val)
    x,y,r=PL[ref]; fp.SetPosition(V(x*G,y*G)); fp.SetOrientationDegrees(r); b.Add(fp)
    for p in fp.Pads():
        nn=padnet.get((ref,p.GetNumber()))
        if nn: p.SetNet(net(nn))
        bb=p.GetBoundingBox()
        px,py=pcbnew.ToMM(p.GetPosition().x),pcbnew.ToMM(p.GetPosition().y)
        pads.append((nn,px,py,pcbnew.ToMM(bb.GetWidth())/2,pcbnew.ToMM(bb.GetHeight())/2, p.GetAttribute()==pcbnew.PAD_ATTRIB_NPTH))
        padpos[(ref,p.GetNumber())]=(px,py)
assert set(PL)==set(r for r in comps if not r.startswith('#')), set(PL)^set(comps)
holes=[padpos[(h,'')] for h in ('H1','H2','H3','H4')]
# ---- geometry helpers (mm)
def pseg(px,py,ax,ay,bx,by):
    dx,dy=bx-ax,by-ay; L=dx*dx+dy*dy
    u=0 if L==0 else max(0,min(1,((px-ax)*dx+(py-ay)*dy)/L))
    return math.hypot(px-ax-u*dx,py-ay-u*dy)
def segseg(a,b_,c,d):
    def cross(o,p,q): return (p[0]-o[0])*(q[1]-o[1])-(p[1]-o[1])*(q[0]-o[0])
    if a!=b_ and c!=d and cross(a,b_,c)*cross(a,b_,d)<0 and cross(c,d,a)*cross(c,d,b_)<0: return 0.0
    return min(pseg(*a,*c,*d),pseg(*b_,*c,*d),pseg(*c,*a,*b_),pseg(*d,*a,*b_))
def inpoly(x,y,poly):
    c=False
    for (x1,y1),(x2,y2) in zip(poly,poly[1:]+poly[:1]):
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
mansegs=[(n,w,a,c) for n,w,pts in MAN for a,c in zip(pts,pts[1:])]
for n in MANNETS|{'GND'}:      # every hand-routed pad must sit on its hand-drawn track
    for (nn,x,y,hx,hy,_) in pads:
        if nn==n and (n in MANNETS or inpoly(x,y,KEEP)):
            assert min(pseg(x,y,*a,*c) for m,w,a,c in mansegs if m==n)<0.01,(n,x,y)
# ---- grid
NX,NY=int(W/P)+1,int(H/P)+1
FREE,BLK=None,-1
own=[[[FREE]*NY for _ in range(NX)] for _ in (0,1)]
viaok=[[True]*NY for _ in range(NX)]
near=defaultdict(list)   # cell -> [(distance to pad edge, pad net)]
center={}   # (i,j)->net
def rdist(cx,cy,x,y,hx,hy): return math.hypot(max(abs(cx-x)-hx,0),max(abs(cy-y)-hy,0))
def claim(l,i,j,n):
    o=own[l][i][j]
    if o is FREE or o=='N48~': own[l][i][j]=n
    elif o!=n: own[l][i][j]=BLK
for i in range(NX):
    for j in range(NY):
        if i<2 or j<2 or i>NX-3 or j>NY-3 or any(math.hypot(i*P-hx,j*P-hy)<HOLE_R+0.3 for hx,hy in holes):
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
            elif n=='N48' and d<2.0:
                for l in (0,1):
                    if own[l][i][j] is FREE: own[l][i][j]='N48~'
            if d<1.4: near[(i,j)].append((d-(0.33 if npth else 0),None if npth else n))
            if d<0.68: viaok[i][j]=False
    if n:
        assert center.get((ci,cj),n)==n,(ci,cj,n); center[(ci,cj)]=n
for (n,w,a,c) in mansegs:           # hand-drawn tracks: block the top layer beside them; nothing crosses N48 on either layer
    R=int((w/2+2.5)/P)+2
    for i in range(int(min(a[0],c[0])/P)-R,int(max(a[0],c[0])/P)+R+1):
        for j in range(int(min(a[1],c[1])/P)-R,int(max(a[1],c[1])/P)+R+1):
            if not(0<=i<NX and 0<=j<NY): continue
            d=pseg(i*P,j*P,*a,*c)-w/2
            if d<0.7: claim(0,i,j,n)
            if d<0.55: viaok[i][j]=False
            if n=='N48' and d<2.15:
                for l in (0,1):
                    if own[l][i][j] is FREE: own[l][i][j]='N48~'
                viaok[i][j]=False
for (ci,cj),n in center.items():
    own[0][ci][cj]=own[1][ci][cj]=n
segs=[]; vias=[]
def usable(l,i,j,n,hw):
    o=own[l][i][j]
    if not(o is FREE or o==n): return False
    return all(pn==n or d>=hw+0.27 for d,pn in near.get((i,j),()))
DIRS=((1,0),(-1,0),(0,1),(0,-1))
def search(n,tree,todo,hw):
    dist={}; prev={}; pq=[]
    for (l,i,j) in tree:
        s=(l,i,j,4); dist[s]=0; pq.append((0,s))
    heapq.heapify(pq)
    while pq:
        d,s=heapq.heappop(pq)
        if d>dist.get(s,1e9): continue
        l,i,j,k=s
        if (i,j) in todo:
            path=[s]
            while s in prev: s=prev[s]; path.append(s)
            return path
        for k2,(di,dj) in enumerate(DIRS):
            a,c=i+di,j+dj
            if not(0<=a<NX and 0<=c<NY) or not usable(l,a,c,n,hw): continue
            cost=(1.0 if l==0 else BCOST)+(0.4 if k not in (4,k2) else 0)     # bottom layer is the ground plane: short hops only
            if own[l][a][c] is FREE and any(own[l][a+e][c+f] not in (FREE,n,BLK,'N48~') for e,f in DIRS if 0<=a+e<NX and 0<=c+f<NY): cost+=0.6
            t2=(l,a,c,k2)
            if d+cost<dist.get(t2,1e9): dist[t2]=d+cost; prev[t2]=s; heapq.heappush(pq,(d+cost,t2))
        if usable(1-l,i,j,n,hw):
            isc=center.get((i,j))==n
            if isc or (viaok[i][j] and own[0][i][j] is FREE and own[1][i][j] is FREE):
                cost=0 if isc else 10
                t2=(1-l,i,j,4)
                if d+cost<dist.get(t2,1e9): dist[t2]=d+cost; prev[t2]=s; heapq.heappush(pq,(d+cost,t2))
    return None
def route(n,width,only=None):
    cells=[(round(x/P),round(y/P)) for (nn,x,y,hx,hy,_) in pads if nn==n]
    cells=list(dict.fromkeys(cells))
    if len(cells)<2: return 0
    tree={(l,)+cells[0] for l in (0,1)}; todo=set(cells[1:]); fails=0
    for (m,l,i,j,a,c,w) in segs:
        if m==n: tree.add((l,i,j)); tree.add((l,a,c)); todo.discard((i,j)); todo.discard((a,c))
    if only is not None: todo&=set(only)
    while todo:
        for w in [x for x in dict.fromkeys((width,0.5,0.3)) if x<=width]:
            path=search(n,tree,todo,w/2)
            if path: break
        if not path:
            fails+=len(todo); print('FAIL',n,[(round(i*P,1),round(j*P,1)) for i,j in todo]); break
        if w!=width: print('narrowed',n,w,'at',(round(path[0][1]*P,1),round(path[0][2]*P,1)))
        for a,c2 in zip(path,path[1:]):
            if a[0]!=c2[0]:
                if center.get((a[1],a[2]))!=n: vias.append((n,a[1],a[2]))
            else: segs.append((n,a[0],a[1],a[2],c2[1],c2[2],w))
        for (l,i,j,_) in path:
            own[l][i][j]=n; tree.add((l,i,j))
            if center.get((i,j))==n: tree.add((1-l,i,j))
        for (n2,i,j) in vias:
            if n2==n: own[0][i][j]=own[1][i][j]=n
        hit=path[0]; todo.discard((hit[1],hit[2]))
        tree.add((0,hit[1],hit[2])); tree.add((1,hit[1],hit[2]))
    return fails
# GND is not routed: the pours carry it, the feed return is drawn by hand. GNDTRACK lists pads the pours miss.
GNDTRACK=[]
first=os.environ.get('FIRST','AP AN BN BP RX0 RX1 W1 W2 5V 3V3').split()
order=first+sorted([n for n in nets if n not in first and n not in MANNETS and n!='GND'],key=lambda n:sum(1 for p in pads if p[0]==n))
fails=sum(route(n,WIDTH.get(n,0.3)) for n in order)
if GNDTRACK: fails+=route('GND',0.5,only=[(round(x/P),round(y/P)) for x,y in GNDTRACK])
# ---- ground stitching vias on a 10.16 mm lattice where both layers are clear
def clear(i,j):
    if not viaok[i][j] or inpoly(i*P,j*P,KEEP): return False
    for e in (-1,0,1):
        for f in (-1,0,1):
            a,c=i+e,j+f
            if not(0<=a<NX and 0<=c<NY) or own[0][a][c] is not FREE or own[1][a][c] is not FREE: return False
    return all(d>=1.0 for d,_ in near.get((i,j),()))
stitch=[(i,j) for i in range(4,NX-3,4) for j in range(4,NY-3,4) if clear(i,j)]
print('nets',len(order),'segments',len(segs),'vias',len(vias),'stitching vias',len(stitch),'unrouted pads',fails)
# ---- emit tracks (merge collinear)
LAY=(pcbnew.F_Cu,pcbnew.B_Cu)
def track(n,l,x1,y1,x2,y2,w):
    t_=pcbnew.PCB_TRACK(b); t_.SetStart(V(x1,y1)); t_.SetEnd(V(x2,y2)); t_.SetWidth(mm(w)); t_.SetLayer(LAY[l]); t_.SetNet(net(n)); b.Add(t_)
adj=defaultdict(set); at=defaultdict(set)
for (n,l,i,j,a,c,w) in segs:
    adj[(n,l,w)].add(tuple(sorted(((i,j),(a,c))))); at[(n,i,j)].add((l,w)); at[(n,a,c)].add((l,w))
for (n,l,w),es in adj.items():
    es=set(es)
    while es:
        (p,q)=es.pop(); d=(q[0]-p[0],q[1]-p[1])
        while ((q,(q[0]+d[0],q[1]+d[1])) in es): es.remove((q,(q[0]+d[0],q[1]+d[1]))); q=(q[0]+d[0],q[1]+d[1])
        while (((p[0]-d[0],p[1]-d[1]),p) in es): es.remove(((p[0]-d[0],p[1]-d[1]),p)); p=(p[0]-d[0],p[1]-d[1])
        track(n,l,p[0]*P,p[1]*P,q[0]*P,q[1]*P,w)
for (n,x,y,hx,hy,npth) in pads:          # stubs for off-grid pads, on the layers a track arrives on
    ci,cj=round(x/P),round(y/P)
    if n and (abs(x-ci*P)>0.01 or abs(y-cj*P)>0.01):
        for l,w in at.get((n,ci,cj),()): track(n,l,ci*P,cj*P,x,y,min(w,0.5))
for (n,w,a,c) in mansegs: track(n,0,*a,*c,w)
def via(n,x,y):
    v=pcbnew.PCB_VIA(b); v.SetPosition(V(x,y)); v.SetWidth(pcbnew.F_Cu,mm(0.8)); v.SetDrill(mm(0.4)); v.SetNet(net(n)); v.SetLayerPair(pcbnew.F_Cu,pcbnew.B_Cu); b.Add(v); return v
for (n,i,j) in vias: via(n,i*P,j*P)
sv=[via('GND',i*P,j*P) for i,j in stitch]
# ---- outline, zones, keepouts
e=pcbnew.PCB_SHAPE(b); e.SetShape(pcbnew.SHAPE_T_RECT); e.SetStart(V(0,0)); e.SetEnd(V(W,H)); e.SetLayer(pcbnew.Edge_Cuts); e.SetWidth(mm(0.1)); b.Add(e)
def poly(z,pts):
    o=z.Outline(); o.NewOutline()
    for x,y in pts: o.Append(mm(x),mm(y))
gz=[]
for l in LAY:
    z=pcbnew.ZONE(b); z.SetLayer(l); z.SetNet(nets['GND']); z.SetLocalClearance(mm(0.4)); z.SetMinThickness(mm(0.25)); z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
    poly(z,[(0,0),(W,0),(W,H),(0,H)]); b.Add(z); gz.append(z)
def nopour(pts):
    k=pcbnew.ZONE(b); k.SetIsRuleArea(True); k.SetDoNotAllowZoneFills(True); k.SetDoNotAllowTracks(False); k.SetDoNotAllowVias(False); k.SetDoNotAllowPads(False); k.SetDoNotAllowFootprints(False)
    ls=pcbnew.LSET(); ls.AddLayer(pcbnew.F_Cu); ls.AddLayer(pcbnew.B_Cu); k.SetLayerSet(ls); poly(k,pts); b.Add(k)
nopour(KEEP)
for hx,hy in holes: nopour([(hx+HOLE_R*math.cos(a*math.pi/12),hy+HOLE_R*math.sin(a*math.pi/12)) for a in range(24)])
filler=pcbnew.ZONE_FILLER(b); filler.Fill(b.Zones())
dead=[v for v in sv if not all(z.HitTestFilledArea(z.GetLayer(),v.GetPosition(),0) for z in gz)]
for v in dead: b.Remove(v)
if dead:
    print('stitching vias dropped (no pour on one side):',len(dead)); pcbnew.ZONE_FILLER(b).Fill(b.Zones())
# ---- silkscreen
JL={'l':pcbnew.GR_TEXT_H_ALIGN_LEFT,'r':pcbnew.GR_TEXT_H_ALIGN_RIGHT,'c':pcbnew.GR_TEXT_H_ALIGN_CENTER}
def silk(s,x,y,size=1.0,just='l',back=False):
    t_=pcbnew.PCB_TEXT(b); t_.SetText(s); t_.SetPosition(V(x,y)); t_.SetLayer(pcbnew.B_SilkS if back else pcbnew.F_SilkS); t_.SetTextSize(pcbnew.VECTOR2I(mm(size),mm(size))); t_.SetTextThickness(mm(max(size*0.15,0.12)))
    t_.SetHorizJustify(JL[just]); t_.SetMirrored(back); b.Add(t_)
def line(pts,back=False,w=0.25):
    for a,c in zip(pts,pts[1:]):
        s_=pcbnew.PCB_SHAPE(b); s_.SetShape(pcbnew.SHAPE_T_SEGMENT); s_.SetStart(V(*a)); s_.SetEnd(V(*c)); s_.SetLayer(pcbnew.B_SilkS if back else pcbnew.F_SilkS); s_.SetWidth(mm(w)); b.Add(s_)
U=lambda x,y,s_,*r,**k: silk(s_,x*G,y*G,*r,**k)
U(3,39.3,'MERLIN bench station port   '+REV,1.2)
U(23.5,39.3,'[ ] A   [ ] B (jack only)',1.0)
U(20.4,3.1,'U1 74ACT244',0.9,just='r'); U(20.4,18.1,'U4 HVD1785',0.9,just='r'); U(XU+2.4,Y0-1.1,'U2 LM393',0.9,just='r')
U(24.5,2.6,'DRIVER 1',1.0); U(24.5,17.6,'DRIVER 2',1.0); U(23,24.1,'PAIR',1.0); U(XU+1.5,2.2,'RECEIVE',1.0,just='c')
U(29.75,13.4,'DRIVER SELECT',0.8,just='c'); U(29,14.2,'W1',0.8,just='c'); U(30.5,14.2,'W2',0.8,just='c')
U(28.4,15.2,'U1',0.8,just='r'); U(28.4,16.2,'pair',0.8,just='r'); U(28.4,17.2,'U4',0.8,just='r'); U(29.75,18.2,'S1: caps at U1',0.8,just='c')
U(29.6,25.9,'TERM 300R',0.8); U(29.6,26.7,'S1: on',0.8)
U(29.6,29.7,'DUMMY 300R',0.8); U(29.6,30.5,'OFF WITH A SET',0.8); U(29.6,31.3,'S1: on, no set',0.8)
U(29.6,32.9,'C1 2n2',0.8); U(29.6,33.7,'S1: on',0.8)
U(XU+1.5,Y0+11.2,'40k nodes:',0.8,just='c'); U(XU+1.5,Y0+11.8,'x10 probe',0.8,just='c')
U(5,25.5,'RESET',0.9); U(8.5,3.3,'PICO 2 W   USB end',0.9,just='c')
for i,s_ in enumerate('4578'): U(23+2*i,34.6,s_,1.0,just='c')
U(21.6,36.2,'AUDIO',0.9,just='r'); U(21.6,36.9,'entry at',0.8,just='r'); U(21.6,37.5,'the edge',0.8,just='r')
U(43,33.3,'+',1.6,just='c'); U(45,33.3,'-48V',1.2,just='c')
silk('FEED: wire entry this side',101.5,98.9,0.8)
U(35,32.2,'1',0.8,just='c'); U(38.5,32.2,'8',0.8,just='c'); U(34.2,31.5,'JACK  3 = -48V  6 = +',0.8)
U(40.6,25.25,'LED2 lit: -48V LIVE',0.8); U(40.6,25.85,'22k+LED2 on 3-6, not rung 4c',0.8)
zone=[(84.6,H-1),(84.6,83),(102.6,83),(102.6,66.5),(W-1,66.5)]
line(zone); line(zone,back=True)
silk('-48V ZONE',W-1.5,68.2,1.0,just='r'); silk('-48V ZONE',112,95,1.6,just='c',back=True); silk('-48V',91.44,99.6,1.2,just='c',back=True)
SHORT={'UART_TX':'TX','UART_RX':'RX','3V3_EN':'3VEN','GND':'G','U4_R':'U4R'}
SIDE={'J12':'l','J6':'l','J7':'r','J8':'r','J10':'r','J11':'r','J9':'r','J5':'l'}
NAME={'J6':'UART','J8':'LOGIC','J10':'SUPPLY','J11':'AUDIO','J9':'RX','J5':'WIRE'}
for fp in b.GetFootprints():
    r=fp.GetReference(); val=fp.GetValue()
    if r in SIDE:
        fp.Reference().SetVisible(False)
        x,y=padpos[(r,'1')]
        if r in NAME: silk(NAME[r],x,y-2.1,0.8,just='c')
        for p in fp.Pads():
            x,y=padpos[(r,p.GetNumber())]; nn=padnet.get((r,p.GetNumber()),'')
            lab=SHORT.get(nn,nn)
            if SIDE[r]=='l': silk(lab,x-1.5,y+0.4,0.8,just='r')
            else: silk(lab,x+1.5,y+0.4,0.8)
    if r[0] in 'RD':
        fp.Reference().SetVisible(False)
        (x1,y1),(x2,y2)=padpos[(r,'1')],padpos[(r,'2')]
        silk(f'{r} '+val.replace('(socket)','skt'),(x1+x2)/2,y1-2.1,0.8,just='c')
    if r[0]=='C':
        fp.Reference().SetVisible(False)
        (x1,y1),(x2,y2)=padpos[(r,'1')],padpos[(r,'2')]
        silk(f'{r} {val.split()[0]}',(x1+x2)/2,y1-(3.4 if r=='C4' else 1.9),0.8,just='c')
    if r[0]=='H' or r in ('U1','U2','U4','A1','LED2','JP1','JP2','J1','J3','J4'): fp.Reference().SetVisible(False)
# ---- report: closest foreign copper to anything on N48 (pads, tracks, pours)
n48=[]; other=[]
def shape_pad(p):
    x,y=pcbnew.ToMM(p.GetPosition().x),pcbnew.ToMM(p.GetPosition().y); sx_,sy_=pcbnew.ToMM(p.GetSize(pcbnew.F_Cu).x)/2,pcbnew.ToMM(p.GetSize(pcbnew.F_Cu).y)/2
    if p.GetShape(pcbnew.F_Cu)==pcbnew.PAD_SHAPE_CIRCLE: return [((x,y),(x,y),sx_)]
    c=[(x-sx_,y-sy_),(x+sx_,y-sy_),(x+sx_,y+sy_),(x-sx_,y+sy_)]
    return [(a,c2,0) for a,c2 in zip(c,c[1:]+c[:1])]
for fp in b.GetFootprints():
    for p in fp.Pads():
        if p.GetAttribute()==pcbnew.PAD_ATTRIB_NPTH: continue
        for s_ in shape_pad(p): (n48 if p.GetNetname()=='N48' else other).append((s_,(0,1),f'pad {fp.GetReference()}.{p.GetNumber()} {p.GetNetname()}'))
for t_ in b.GetTracks():
    if t_.Type()==pcbnew.PCB_VIA_T:
        q=(pcbnew.ToMM(t_.GetPosition().x),pcbnew.ToMM(t_.GetPosition().y)); s_=(q,q,0.4); ly=(0,1); what='via '+t_.GetNetname()
    else:
        s_=((pcbnew.ToMM(t_.GetStart().x),pcbnew.ToMM(t_.GetStart().y)),(pcbnew.ToMM(t_.GetEnd().x),pcbnew.ToMM(t_.GetEnd().y)),pcbnew.ToMM(t_.GetWidth())/2)
        ly=(LAY.index(t_.GetLayer()),); what=f'track {t_.GetNetname()} {"FB"[ly[0]]}.Cu'
    (n48 if t_.GetNetname()=='N48' else other).append((s_,ly,what))
for li,z in enumerate(gz):
    ps=z.GetFilledPolysList(z.GetLayer())
    for o in range(ps.OutlineCount()):
        for ch in [ps.Outline(o)]+[ps.Hole(o,h) for h in range(ps.HoleCount(o))]:
            pts=[(pcbnew.ToMM(ch.CPoint(k).x),pcbnew.ToMM(ch.CPoint(k).y)) for k in range(ch.PointCount())]
            for a,c in zip(pts,pts[1:]+pts[:1]):
                if min(a[0],c[0])>80 and min(a[1],c[1])>60: other.append(((a,c,0),(li,),f'GND pour {"FB"[li]}.Cu'))
best={}
for (a1,a2,ra),la,_ in n48:
    for (c1,c2,rc),lc,what in other:
        if not set(la)&set(lc): continue
        d=segseg(a1,a2,c1,c2)-ra-rc
        if d<best.get(what,1e9): best[what]=d
print('layers N48 copper is on:',sorted({"FB"[l] for s_,ly,w_ in n48 if w_.startswith('track') for l in ly}))
print('closest copper to N48 (pads, tracks and pours):')
for what,d in sorted(best.items(),key=lambda kv:kv[1])[:10]: print(f'  {d:.2f} mm  {what}')
b.BuildConnectivity()
print('unconnected (KiCad connectivity):',b.GetConnectivity().GetUnconnectedCount(True))
print('pour pieces: top',gz[0].GetFilledPolysList(pcbnew.F_Cu).OutlineCount(),'bottom',gz[1].GetFilledPolysList(pcbnew.B_Cu).OutlineCount())
pcbnew.SaveBoard(OUT,b)
import subprocess, json, tempfile, re, os
def drc():
    f=tempfile.mktemp(suffix='.json'); subprocess.run(['kicad-cli','pcb','drc','--severity-all','--format','json','-o',f,OUT],capture_output=True)
    d=json.load(open(f)); os.remove(f); return d
starved=set()
for v in drc()['violations']:
    if v['type']=='starved_thermal':
        for it in v['items']:
            m=re.search(r'pad (\S+) \[GND\] of (\S+)',it['description'])
            if m: starved.add((m.group(2),m.group(1)))
if starved:
    for fp in b.GetFootprints():
        for p in fp.Pads():
            if (fp.GetReference(),p.GetNumber()) in starved: p.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
    pcbnew.ZONE_FILLER(b).Fill(b.Zones()); pcbnew.SaveBoard(OUT,b)
    print('ground pads joined to the pour without thermal spokes (too few spokes on the top layer):',sorted(starved))
d=drc(); import collections
print('KiCad DRC:',dict(collections.Counter(v['type'] for v in d['violations'])),'unconnected',len(d['unconnected_items']))
