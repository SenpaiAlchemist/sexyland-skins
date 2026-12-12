# Convierte la salida de gen.py (JSON de una linea con sufijos SNBT) al formato de CNPC (multilinea, saltos reales)
import re
def parse(s):
    i=0
    def ws():
        nonlocal i
        while i<len(s) and s[i].isspace(): i+=1
    def string():
        nonlocal i
        assert s[i]=='"'; j=i+1; out=''
        while s[j]!='"':
            if s[j]=='\\':
                n=s[j+1]
                if n=='n': out+='\n'
                elif n=='t': out+='\t'
                elif n=='u': out+=chr(int(s[j+2:j+6],16)); j+=4
                else: out+=n
                j+=2
            else: out+=s[j]; j+=1
        i=j+1; return out
    def val():
        nonlocal i
        ws(); c=s[i]
        if c=='{':
            i+=1; o=[]; ws()
            if s[i]=='}': i+=1; return ('o',o)
            while True:
                ws(); k=string(); ws(); assert s[i]==':'; i+=1; v=val(); o.append((k,v)); ws()
                if s[i]==',': i+=1; ws(); 
                if s[i]=='}': i+=1; return ('o',o)
        if c=='[':
            i+=1; a=[]; ws()
            if s[i]==']': i+=1; return ('a',a)
            while True:
                a.append(val()); ws()
                if s[i]==',': i+=1; ws()
                if s[i]==']': i+=1; return ('a',a)
        if c=='"': return ('s',string())
        m=re.match(r'-?[\d.]+(?:[eE][-+]?\d+)?[bBsSlLfFdD]?',s[i:]); i+=len(m.group(0)); return ('n',m.group(0))
    return val()
def pretty(n,ind=0):
    sp=' '*ind
    q=lambda x:'"'+x.replace('\\','\\\\').replace('"','\\"')+'"'
    t,v=n
    if t=='s': return q(v)
    if t=='n': return v
    if t=='a':
        if not v: return '[\n'+sp+']'
        return '[\n'+',\n'.join(' '*(ind+4)+pretty(x,ind+4) for x in v)+'\n'+sp+']'
    if not v: return '{\n'+sp+'}'
    return '{\n'+',\n'.join(' '*(ind+4)+q(k)+': '+pretty(x,ind+4) for k,x in v)+'\n'+sp+'}'
def fmt(s): return pretty(parse(s))
