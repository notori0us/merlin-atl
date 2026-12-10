import re
TOK=re.compile(r'"(?:\\.|[^"\\])*"|[()]|[^\s()]+')
def parse(s):
    st=[[]]
    for t in TOK.findall(s):
        if t=='(': st.append([])
        elif t==')':
            x=st.pop(); st[-1].append(x)
        else: st[-1].append(t)
    return st[0][0]
def dump(x,ind=0):
    if isinstance(x,str): return x
    if all(isinstance(i,str) for i in x): return '('+' '.join(x)+')'
    pad='\n'+'\t'*(ind+1)
    out='('+x[0]
    for i in x[1:]:
        out+= (' '+i) if isinstance(i,str) else pad+dump(i,ind+1)
    return out+'\n'+'\t'*ind+')'
_cache={}
def lib(name):
    if name not in _cache:
        _cache[name]=parse(open(f'/usr/share/kicad/symbols/{name}.kicad_sym').read())
    return _cache[name]
def sym(libname,name):
    for x in lib(libname)[1:]:
        if isinstance(x,list) and x[0]=='symbol' and x[1]==f'"{name}"': return x
    raise KeyError(name)
def get(x,k):
    for i in x:
        if isinstance(i,list) and i[0]==k: return i
def pins(s):
    out=[]
    for sub in s:
        if isinstance(sub,list) and sub[0]=='symbol':
            m=re.match(r'"(.*)_(\d+)_(\d+)"$',sub[1]); unit=int(m.group(2))
            for p in sub:
                if isinstance(p,list) and p[0]=='pin':
                    at=get(p,'at'); 
                    out.append(dict(unit=unit,type=p[1],x=float(at[1]),y=float(at[2]),a=int(float(at[3])),
                        name=get(p,'name')[1].strip('"'),num=get(p,'number')[1].strip('"'),len=float(get(p,'length')[1])))
    return out
