import io,re,json,subprocess,sys
W='0-INBOX/temp/TOC-tsongkhapa/ingest/'
SRC='1-SOURCES/Commentaries/དབུ་མ་རྒྱན་ཟིན་བྲིས། ཙོང་ཁ་པ།.md'
orig=io.open(W+'original.md',encoding='utf-8').read()
text=orig
def split_before(s):
    global text
    assert text.count(s)==1,(s,text.count(s))
    i=text.index(s)
    text=text[:i].rstrip(' ')+'\n\n'+text[i:]
for s in ['དང་པོ་ནི། མདྷྱ་མ་ཀ་ནི','གཉིས་པ་ནི་སླའོ།','གསུམ་པ་ལ་གསུམ། །བཤད་པ་ལ་འཇུག','གཉིས་པ་ནི་རབ་ཏུ་འབད','དོགས་གཅོད་གཉིས་པ་ནི།','གཉིས་པ་ལ་གཉིས། གཅིག་དང་དུ་བྲལ','གཉིས་པ་ལ་གཉིས། ཕྱོགས་ཆོས']:
    split_before(s)
io.open(W+'split.md','w',encoding='utf-8').write(text)
L=text.split('\n')
def line(ctx):
    h=[i+1 for i,l in enumerate(L) if ctx in l]; assert len(h)==1,(ctx,h); return h[0]
def start(ctx):
    h=[i+1 for i,l in enumerate(L) if l.startswith(ctx)]; assert len(h)==1,(ctx,h); return h[0]
tree={}
for l in io.open('0-INBOX/temp/TOC-tsongkhapa/toc-tree-tsongkhapa.md',encoding='utf-8'):
    m=re.match(r'\s*\* (1(?:\.\d+)+) (.*?)\s*\[\[(.*)\]\]',l)
    if m and m.group(3)!='?': tree[m.group(1)]=m.group(2)
def shad(t):
    t=t.strip().rstrip('་')
    return t+('་།' if t.endswith('ང') else '།')
A=start('དབུ་མའི་རྒྱན་ལ་ལྔ།'); T=start('གསུམ་པ་ལ་གསུམ།'); U=start('དང་པོ་ལ་དྲུག') if False else start('གཉིས་པ་ལ་བཞི།')
Q=line('འདིར་དགོས་པ་བཞི་ཡོད་དེ'); R=start('གཉིས་པ་ལ་གཉིས། གཅིག'); D=line('འདིར་དཔྱད་པར་བྱ་བ་གཉིས་ཡོད་དེ'); P=start('གཉིས་པ་ལ་གཉིས། ཕྱོགས'); E=start('དང་པོ་ལ་གསུམ། རྟགས་གཉིས')
# node: (body line, restatement, parent line, term in parent)
N={
'1.1':(start('དང་པོ་ནི། མདྷྱ'),'དང་པོ་',A,'མཚན་གྱི་དོན'),
'1.2':(start('གཉིས་པ་ནི་སླའོ'),'གཉིས་པ་',A,'འགྱུར་གྱི་ཕྱག'),
'1.3':(T,'གསུམ་པ་',A,'བསྟན་བཅོས་དངོས'),
'1.3.1':(T,'དང་པོ་',T,'བཤད་པ་ལ་འཇུག་པའི་བྱ་བ'),
'1.3.1.1':(T,None,T,'མཆོད་པར་བརྗོད་པ་'),
'1.3.1.2':(start('གཉིས་པ་ནི་རབ'),'གཉིས་པ་',T,'བརྩམ་པར་དམ་བཅའ་བ'),
'1.3.2':(U,'གཉིས་པ་',T,'བཤད་པ་ཉིད་ཉེ་བར་དགོད་པ'),
'1.3.2.1':(U,'དང་པོ་',U,'དབུ་མ་པའི་བདེན་པ་གཉིས་རྣམ་པར་བཞག་པ'),
'1.3.2.1.1':(U,None,U,'དངོས་པོ་ཐམས་ཅད་དོན་དམ་པར་རང་བཞིན་མེད་པར་བསྟན་པ'),
'1.3.2.1.1.1':(start('དང་པོ་ནི། དེ་ལ་ནས'),'དང་པོ་',U,'རང་བཞིན་མེད་པ་སྒྲུབ་པའི་སྒྲུབ་བྱེད་གཉིས་ཀྱི་གོ་རིམ'),
'1.3.2.1.1.1.1':(start('དོགས་གཅོད་དང་པོ་'),'དོགས་གཅོད་དང་པོ་',Q,'དད་པས་འབྲང་བ་རྣམས་རིགས་པས་མ་གྲུབ་བར་དུ་ལུང་ལ་ཡིད་མི་ཆེས་ན། ཆོས་ཀྱི་རྗེས་འབྲང་དང་ཁྱད་མེད་པར་འགྱུར་བ'),
'1.3.2.1.1.1.2':(start('དོགས་གཅོད་གཉིས་པ་'),'དོགས་གཅོད་གཉིས་པ་',Q,'སྔོན་དུ་རིགས་པས་བསྒྲུབས་རྗེས་སུ་ལུང་གིས་བསྒྲུབས་ན'),
'1.3.2.1.1.1.3':(start('དོགས་གཅོད་གསུམ་པ་'),'དོགས་གཅོད་གསུམ་པ་',Q,'དངོས་སྟོབས་ཀྱི་རིགས་པ་དང་བྲལ་བའི་ལུང་ལ་ཡིད་ཆེས་མི་ནུས་ན'),
'1.3.2.1.1.1.4':(start('དོགས་གཅོད་བཞི་པ་'),'དོགས་གཅོད་བཞི་པ་',Q,'གཅིག་ཏུ་བྲལ་གྱི་རྟགས་དངོས་སྟོབས་ཀྱི་རྟགས་སུ་ཁས་ལེན'),
'1.3.2.1.1.2':(R,'གཉིས་པ་',U,'ཐོག་མར་རིགས་པའི་སྒྲུབ་བྱེད'),
'1.3.2.1.1.2.1':(start('དང་པོ་ནི། གང་དག'),'དང་པོ་',R,'གཅིག་དང་དུ་བྲལ་གྱི་སྦྱོར་བ་བཀོད་དེ་མདོར་བསྟན་པ་'),
'1.3.2.1.1.2.1.1':(D,'དང་པོ་',D,'སྦྱོར་བ་འདི་ཐལ་རང་གཉིས་གང་ཡིན་བརྟགས་ན་མི་འཐད་པ་'),
'1.3.2.1.1.2.1.2':(start('གཉིས་པ་ནི་སྦྱོར་བ་འདིའི'),'གཉིས་པ་',D,'བརྟགས་ཆོས་གཉིས་དགག་པ་གཉིས། གང་ཡིན་བརྟགས་ན་མི་འཐད་པ'),
'1.3.2.1.1.2.2':(P,'གཉིས་པ་',R,'སྦྱོང་བ་དེའི་ཚུལ་བསྒྲུབས་པས་རྒྱས་པར་བཤད་པ'),
'1.3.2.1.1.2.2.1':(E,'དང་པོ་',P,'ཕྱོགས་ཆོས་བསྒྲུབ་པ་'),
'1.3.2.1.1.2.2.1.1':(E,'དང་པོ་',E,'རྟགས་གཉིས་བསྒྲུབ་པ་'),
'1.3.2.1.1.2.2.1.1.1':(E,'དང་པོ་',E,'བདེན་པའི་གཅིག་བྲལ་སྒྲུབ་པ་'),
'1.3.2.1.1.2.2.1.1.1.1':(E,'དང་པོ་',E,'ཤེས་བྱ་ལ་གཅིག་དགག་པ་'),
'1.3.2.1.1.2.2.1.1.1.1.1':(E,'དང་པོ་',E,'རྟག་པ་'),
'1.3.2.1.1.2.2.1.1.1.1.1.1':(start('དང་པོ་ནི་གཏན་ཚིགས'),'དང་པོ་',E,'རྟག་པས་འབྲས་བུ་བསྐྱེད་པ་ལ་གཅིག་དགག་པ་'),
'1.3.2.1.1.2.2.1.1.1.1.1.2':(start('གཉིས་པ་ནི། རང་གི་སྡེ་པ'),'གཉིས་པ་',E,'རྟག་པས་འབྲས་བུ་མི་བསྐྱེད་པ་ལ་གཅིག་དགག་པ་'),
'1.3.2.1.1.2.2.1.1.1.1.1.3':(start('གསུམ་པ་ནི། འདི་ཐམས་ཅད'),'གསུམ་པ་',E,'རྟག་པ་དཔྱད་པའི་གཞིར་མི་འཛིན་པའི་ཚུལ་བསྟན་པ'),
'1.3.2.1.1.2.2.1.1.1.1.2':(start('དེ་དཀའ་འགྲེལ་གྱི་གང་ཟག'),'གང་ཟག་འགོག་པ་',E,'གང་ཟག་'),
}
assert list(N)==list(tree),set(N)^set(tree)
secs=[]
for k,(b,r,p,term) in N.items():
    s={'depth':k.count('.'),'heading_title':shad(tree[k]),'body_start_line':b,'announced_in_parent':{'line':p,'term':term}}
    if r: s['restatement']=r
    secs.append(s)
json.dump({'source_file':W+'split.md','sections':secs},io.open(W+'annotation.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
if __import__('os').path.exists(W+'tagged.md'): __import__('os').remove(W+'tagged.md')
r=subprocess.run([sys.executable,'4-SYSTEM/Skills/tag-inline-toc/scripts/tag_inline_toc.py','render','--input',W+'split.md','--annot',W+'annotation.json','--output',W+'tagged.md'],capture_output=True,text=True,encoding='utf-8')
print(r.stdout,r.stderr); assert r.returncode==0
# frame headings, and keep a heading above the transclusion that opens its section
O=io.open(W+'tagged.md',encoding='utf-8').read().split('\n')
i=0
while i<len(O):
    if O[i].startswith('##'):
        j=i; 
        while j<len(O) and (O[j].startswith('##') or not O[j].strip()): j+=1
        block=[x for x in O[i:j] if x.strip()]
        k=i-1; trans=[]
        while k>=0 and (not O[k].strip() or O[k].startswith('![[')):
            if O[k].startswith('![['): trans.insert(0,O[k])
            k-=1
        if trans:
            new=['']
            for h in block: new+=[h,'']
            for t in trans: new+=[t,'']
            O[k+1:j]=new; i=k+1+len(new); continue
        i=j; continue
    i+=1
def frame(prefix,h):
    n=[n for n,l in enumerate(O) if l.startswith(prefix)]; assert len(n)==1,prefix
    O[n[0]:n[0]]=[h,'']
frame('འཇམ་དཔལ་དབྱངས་ཀྱིས','## མཆོད་བརྗོད། ^I-0')
frame('ༀ་སྭ་སྟི།','## བསྔོ་བ། ^a-0')
out=re.sub(r'\n{3,}','\n\n','\n'.join(O))
def sig(t):
    t=re.sub(r'(?m)^##+ .*\^[0-9Ia-]+-0\s*$','',t); t=re.sub(r'\[\[#\^[^\]|]*\|([^\]]*)\]\]',r'\1',t); return re.sub(r'\s','',t)
assert sig(out)==sig(orig),'prose changed'
io.open(W+'final.md','w',encoding='utf-8',newline='\n').write(out)
print('prose identical to original (ignoring whitespace): OK')
