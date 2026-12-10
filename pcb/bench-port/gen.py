import sx, uuid, math, sys, copy
OUT=sys.argv[1]
U=lambda: f'(uuid "{uuid.uuid4()}")'
ROOT=str(uuid.uuid4())
libsyms={}; body=[]
def base(lib,name):
    s=sx.sym(lib,name)
    while sx.get(s,'extends'):
        name=sx.get(s,'extends')[1].strip('"'); s=sx.sym(lib,name)
    return name,s
def q(s): return '"'+s.replace('"','\\"')+'"'
def rot(x,y,r):
    c,s=round(math.cos(math.radians(r))),round(math.sin(math.radians(r)))
    return x*c-y*s, x*s+y*c
def label(net,x,y,dx,dy):
    ang={(1,0):0,(-1,0):180,(0,-1):90,(0,1):270}[(dx,dy)]
    just='right' if ang in(180,) else 'left'
    body.append(f'(label {q(net)} (at {x:.2f} {y:.2f} {ang}) (effects (font (size 1.27 1.27)) (justify {just} bottom)) {U()})')
def text(t,x,y,size=2):
    body.append(f'(text {q(t)} (exclude_from_sim no) (at {x} {y} 0) (effects (font (size {size} {size}) (bold yes)) (justify left bottom)) {U()})')
used=set()
def place(lib,name,ref,val,x,y,nets,r=0,units=(1,),fp='',unitpos=None,stub=2.54):
    g=lambda v: round(round(v/2.54)*2.54,2)
    x,y=g(x),g(y); unitpos={k:(g(a),g(b)) for k,(a,b) in (unitpos or {}).items()}
    name,s=base(lib,name); lid=f'{lib}:{name}'
    if lid not in libsyms:
        t=copy.deepcopy(s); t[1]=q(lid); libsyms[lid]=t
    P=sx.pins(s); assert ref not in used, ref; used.add(ref)
    seen=set()
    for u in units:
        ux,uy=(unitpos or {}).get(u,(x,y))
        pinl=[]
        for p in P:
            if p['unit'] not in (0,u): continue
            px,py=rot(p['x'],p['y'],r); X,Y=ux+px,uy-py
            ox,oy=rot(-math.cos(math.radians(p['a'])),-math.sin(math.radians(p['a'])),r)
            ox,oy=round(ox),-round(oy)
            pinl.append(f'(pin {q(p["num"])} {U()})')
            if (X,Y) in seen: continue
            seen.add((X,Y))
            net=nets.get(p['num'],'MISSING')
            assert net!='MISSING',(ref,p['num'],p['name'])
            if net is None:
                body.append(f'(no_connect (at {X:.2f} {Y:.2f}) {U()})')
            else:
                ex,ey=X+ox*stub,Y+oy*stub
                body.append(f'(wire (pts (xy {X:.2f} {Y:.2f}) (xy {ex:.2f} {ey:.2f})) (stroke (width 0) (type default)) {U()})')
                label(net,ex,ey,ox,oy)
        hide='(hide yes)'
        two=len(P)<=2 and not lib.startswith('Conn')
        ry,vy=((uy-2.2,uy+3.6) if two else (uy-1,uy+1))
        if not two:
            ys=[uy-rot(p['x'],p['y'],r)[1] for p in P if p['unit'] in(0,u)] or [uy]
            ry=min(ys)-7.5; vy=min(ys)-5
        fx=ux if two else min([ux+rot(p['x'],p['y'],r)[0] for p in P if p['unit'] in(0,u)] or [ux])
        fj='' if two else '(justify left)'
        body.append(f'''(symbol (lib_id {q(lid)}) (at {ux:.2f} {uy:.2f} {r}) (unit {u}) (exclude_from_sim no) (in_bom yes) (on_board yes) (dnp no) {U()}
 (property "Reference" {q(ref)} (at {fx:.2f} {ry:.2f} {r}) (effects (font (size 1.27 1.27)) {fj}))
 (property "Value" {q(val)} (at {fx:.2f} {vy:.2f} {r}) (effects (font (size 1.27 1.27)) {fj}))
 (property "Footprint" {q(fp)} (at {ux:.2f} {uy:.2f} 0) (effects (font (size 1.27 1.27)) {hide}))
 (property "Datasheet" "" (at {ux:.2f} {uy:.2f} 0) (effects (font (size 1.27 1.27)) {hide}))
 (property "Description" "" (at {ux:.2f} {uy:.2f} 0) (effects (font (size 1.27 1.27)) {hide}))
 {' '.join(pinl)}
 (instances (project "bench-port" (path "/{ROOT}" (reference {q(ref)}) (unit {u})))))''')
FP=dict(R='Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal',C='Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P2.50mm',C5mm='Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm',
 JP3='Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical',
 CP='Capacitor_THT:CP_Radial_D5.0mm_P2.00mm',LED='LED_THT:LED_D5.0mm',D='Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal',
 JP='Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical',SW='Button_Switch_THT:SW_PUSH_6mm')
class Block:
    def __init__(s,title,x,y,cols=1,pitch=62):
        s.x,s.y,s.i,s.cols,s.pitch=x,y,0,cols,pitch; text(title,x-20,y-8)
    def pos(s):
        c,r=s.i%s.cols,s.i//s.cols; s.i+=1
        return s.x+c*s.pitch, s.y+r*10.16
    def R(s,ref,val,a,b): place('Device','R',ref,val,*s.pos(),{'1':a,'2':b},r=90,fp=FP['R'])
    def C(s,ref,val,a,b,pol=False,fp=None): place('Device','C_Polarized' if pol else 'C',ref,val,*s.pos(),{'1':a,'2':b},r=90,fp=FP[fp or ('CP' if pol else 'C')])
    def SEL(s,ref,val,a,c,b_): place('Jumper','Jumper_3_Bridged12',ref,val,*s.pos(),{'1':a,'2':c,'3':b_},fp=FP['JP3'])
    def JP(s,ref,val,a,b,closed=True): place('Jumper','Jumper_2_Bridged' if closed else 'Jumper_2_Open',ref,val,*s.pos(),{'1':a,'2':b},fp=FP['JP'])
    def LED(s,ref,val,k,a): place('Device','LED',ref,val,*s.pos(),{'1':k,'2':a},fp=FP['LED'])
    def D(s,ref,val,k,a): place('Diode','1N4001',ref,val,*s.pos(),{'1':k,'2':a},fp=FP['D'])
    def skip(s,n=1): s.i+=n
def conn(ref,val,x,y,nets,screw=False):
    n=len(nets)
    if screw:
        place('Connector',f'Screw_Terminal_01x{n:02d}',ref,val,x,y,{str(i+1):v for i,v in enumerate(nets)},
              fp=f'TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-{n}-5.08_1x{n:02d}_P5.08mm_Horizontal')
    else:
        place('Connector',f'Conn_01x{n:02d}_Pin',ref,val,x,y,{str(i+1):v for i,v in enumerate(nets)},
              fp=f'Connector_PinHeader_2.54mm:PinHeader_1x{n:02d}_P2.54mm_Vertical')

# ---------------- Pico
text('PICO 2 W (in two 1x20 sockets)',25,30)
spare={4:'GP2',5:'GP3',6:'GP4',7:'GP5',10:'GP7',11:'GP8',12:'GP9',14:'GP10',15:'GP11',16:'GP12',17:'GP13',19:'GP14',20:'GP15',26:'GP20',31:'GP26',32:'GP27',34:'GP28'}
# draft 4: the six port signals are on the Pico's right-hand column (GP16-GP19, GP21, GP22), next to the chips
pn={1:'UART_TX',2:'UART_RX',29:'EN1#',27:'EN0#',22:'RX1',21:'RX0',9:'LED1',25:'DE',24:'D',30:'RUN',33:'AGND',35:None,36:'3V3',37:'3V3_EN',39:None,40:'5V'}
pn.update(spare)
for g in (3,8,13,18,23,28,38): pn[g]='GND'
place('MCU_Module','RaspberryPi_Pico','A1','Pico 2 W',70,85,{str(k):v for k,v in pn.items()},fp='Module:RaspberryPi_Pico_Common_THT')
b=Block('PICO SUPPORT',40,145,cols=2)
place('Switch','SW_Push','SW2','reset',*b.pos(),{'1':'RUN','2':'GND'},fp=FP['SW'])
b.R('R16','1k','LED1','LED1_A'); b.LED('LED1','status','GND','LED1_A'); b.C('C4','10u 16V','5V','GND',pol=True)
conn('J6','UART',30,215,['UART_TX','UART_RX','GND'])
conn('J12','Pico pins 1-20',62,255,[pn[k] for k in range(1,21)])
conn('J7','Pico pins 40-21',88,255,[pn[k] for k in range(40,20,-1)])
conn('J10','supplies',30,240,['5V','GND','3V3','GND'])

# ---------------- driver 1
text('SEND, DRIVER 1: U1 SN74ACT244N (socket). JP1 and JP2 choose the driver: 1-2 = U1, 2-3 = U4',140,30)
u1={1:'EN1#',19:'EN0#',2:'5V',4:'5V',11:'5V',13:'5V',6:'GND',8:'GND',15:'GND',17:'GND',
    18:'Y1H',16:'Y1H',14:'Y1L',12:'Y1L',9:'Y2H',7:'Y2H',5:'Y2L',3:'Y2L',20:'5V',10:'GND'}
place('74xx','74HCT244','U1','SN74ACT244N',165,65,{str(k):v for k,v in u1.items()},fp='Package_DIP:DIP-20_W7.62mm_Socket')
b=Block('',215,45,cols=2)
b.R('R1','4k7','3V3','EN1#'); b.R('R2','4k7','3V3','EN0#')
b.R('R3','180 Ru1 (socket)','Y1H','U1W1'); b.R('R4','150 Rd2 (socket)','Y1L','U1W2')
b.R('R5','180 Ru2 (socket)','Y2H','U1W2'); b.R('R6','150 Rd1 (socket)','Y2L','U1W1')
b.SEL('JP1','W1: U1 | pair | U4','U1W1','W1','U4W1'); b.SEL('JP2','W2: U1 | pair | U4','U1W2','W2','U4W2')
b.C('C2','100n','5V','GND')

# ---------------- driver 2
text('SEND, DRIVER 2: U4 SN65HVD1785P (socket). Chosen on JP1 and JP2 (position 2-3)',140,110)
place('Interface_UART','SN65HVD1780','U4','SN65HVD1785P',165,135,{'1':'U4_R','2':'5V','3':'DE','4':'D','5':'GND','6':'U4_A','7':'U4_B','8':'5V'},fp='Package_DIP:DIP-8_W7.62mm_Socket')
b=Block('',215,125,cols=2)
b.R('R7','150 Ra (socket)','U4_A','U4W1'); b.R('R8','150 Rbb (socket)','U4_B','U4W2')
b.R('R9','4k7','DE','GND'); b.C('C5','100n','5V','GND')

# ---------------- pair
b=Block('THE PAIR: termination, dummy set, edge capacitor, bias. No clamp diodes.',160,175,cols=3,pitch=50)
b.R('R10','150 Rt1','W1','RT_M'); b.R('R11','150 Rt2','RT_M','RT_J'); b.JP('JP5','termination','RT_J','W2')
b.R('R12','150 dummy','W1','DM_M'); b.R('R13','150 dummy','DM_M','DM_J'); place('Jumper','Jumper_3_Bridged12','JP6','dummy set: 1-2 on, 2-3 parked; OFF with a set',*b.pos(),{'1':'DM_J','2':'W2','3':None},fp=FP['JP3'])
b.C('C1','2n2 C0G','W1','C1_J',fp='C5mm'); b.JP('JP7','edge capacitor','C1_J','W2'); b.skip()
b.R('R14','120k Rb1 (socket)','5V','W1'); b.R('R15','120k Rb2 (socket)','5V','W2')

# ---------------- jack and feed
text('STATION JACK and FEED ENTRY. N48 = -48 V: jack pin 3, J3, D2, R17 only',140,225)
place('Connector','8P8C','J1','station jack, unshielded',165,255,{'1':'W1','2':'W2','3':'N48','4':'A4','5':'A5','6':'GND','7':'A7','8':'A8'},fp='Connector_RJ:RJ45_Amphenol_54602-x08_Horizontal')
conn('J3','FEED: 1 = pin 3 (-48 V), 2 = pin 6 (+)',225,245,['N48','GND'],screw=True)
b=Block('',290,240,cols=1)
b.D('D2','1N4007','GND','N48'); b.LED('LED2','feed live','LED2_K','GND'); b.R('R17','22k','LED2_K','N48')
conn('J4','audio pairs',225,270,['A4','A5','A7','A8'],screw=True)

# ---------------- receive
text('RECEIVE: U2 LM393P (socket)',320,30); text('Trip 0.83 V rising / 0.72 V falling with 270k; 330k: 0.68 / 0.57 V',320,35,1.5)
place('Comparator','LM393','U2','LM393P',340,55,{'1':'RX1','2':'AN','3':'AP','5':'BP','6':'BN','7':'RX0','4':'GND','8':'5V'},units=(1,2,3),
      unitpos={1:(345,60),2:(345,85),3:(390,72)},fp='Package_DIP:DIP-8_W7.62mm_Socket')
b=Block('U2a: RX1 high = pin 1 higher (bit 1)',340,120,cols=2,pitch=45)
b.R('R20','68k','W1','AP'); b.R('R25','68k','W2','AN')
b.R('R21','150k','AP','GND'); b.R('R26','150k','AN','GND')
b.R('R22','270k (socket)','AP','GND'); b.R('R27','270k (socket)','AN','3V3')
b.R('R23','1M','AP','AP_H'); b.R('R28','1M','AN','AN_H')
b.R('R24','1M','AP_H','RX1'); b.R('R29','1M','AN_H','GND')
b.R('R40','4k7','3V3','RX1'); b.C('C3','100n','5V','GND')
b=Block('U2b: RX0 high = pin 2 higher (bit 0)',340,200,cols=2,pitch=45)
b.R('R30','68k','W2','BP'); b.R('R35','68k','W1','BN')
b.R('R31','150k','BP','GND'); b.R('R36','150k','BN','GND')
b.R('R32','270k (socket)','BP','GND'); b.R('R37','270k (socket)','BN','3V3')
b.R('R33','1M','BP','BP_H'); b.R('R38','1M','BN','BN_H')
b.R('R34','1M','BP_H','RX0'); b.R('R39','1M','BN_H','GND')
b.R('R41','4k7','3V3','RX0')

# ---------------- headers
text('HEADERS (AD3, meter, debug probe)',20,200)
conn('J5','wire',110,215,['W1','GND','W2','GND'])
conn('J9','receiver',110,238,['AP','AN','BP','BN','GND'])
conn('J11','audio',110,262,['A4','A5','A7','A8','GND'])
conn('J8','logic',30,268,['EN1#','EN0#','RX1','RX0','DE','D','U4_R','GND'])
for i in range(6):
    place('Mechanical','MountingHole',f'H{i+1}','M3' if i<4 else 'cable tie',150+i*12,285,{},fp='MountingHole:MountingHole_3.2mm_M3' if i<4 else 'MountingHole:MountingHole_2.7mm_M2.5')
ls='\n'.join(sx.dump(v,1) for v in libsyms.values())
open(OUT,'w').write(f'''(kicad_sch (version 20250114) (generator "eeschema") (generator_version "9.0") (uuid "{ROOT}") (paper "A3")
 (title_block (title "MERLIN bench station port") (date "2026-12-10") (rev "draft 4") (comment 1 "Generated from BENCH-PCB.md; nets joined by label") (comment 2 "DRAFT 4 after two rounds of review and a routing pass on 2026-12-10: not ordered"))
 (lib_symbols
{ls}
 )
'''+'\n'.join(body)+'''
 (sheet_instances (path "/" (page "1")))
 (embedded_fonts no)
)
''')
