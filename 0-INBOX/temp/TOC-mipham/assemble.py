import re
d='0-INBOX/temp/TOC-mipham'; T='0-INBOX/TOCs'
lines=[]
for k in range(1,6):
    for l in open(f'{d}/anchors-part-{k}.md',encoding='utf-8-sig').read().split('\n'):
        if re.match(r'\s*\* ',l): lines.append(l.rstrip())
def after_subtree(num, new):
    i=max(j for j,l in enumerate(lines) if re.match(rf'\s*\* {re.escape(num)}[. ]',l))
    lines[i+1:i+1]=new
after_subtree('1.4',[
 '      * 1.4.1 ཕྱི་རོལ་སེར་སྐྱ་པ་ [[འདི་ལྟར་ཕྱི་རོལ་སེར་སྐྱ་པ་དག་ནི།]]',
 '      * 1.4.2 གཉིས་པ་འཇིག་རྟེན་གྱི་ལམ་ལས་འཕགས་པ་རང་སྡེ་ནང་པ་སངས་རྒྱས་པ་ [[གཉིས་པ་འཇིག་རྟེན་གྱི་ལམ་ལས་འཕགས་པ་རང་སྡེ་ནང་པ་སངས་རྒྱས་པ་ལའང་།]]'])
after_subtree('2.1.3.1.3.1',[
 ' '*3*6+'* 2.1.3.1.3.1.1 སྤང་བྱ་སྤོང་ཚུལ་གྱི་འཕྲོས་དོན་ [[སྤང་བྱ་སྤོང་ཚུལ་གྱི་འཕྲོས་དོན་ཅུང་ཟད་སྨོས་ན།]]'])
head='## དཀར་ཆག / Table of Contents\n\n'
open(f'{T}/toc-tree-mipham-anchored.md','w',encoding='utf-8').write(head+'\n'.join(lines)+'\n')
plain=[re.sub(r'\s*\[\[.*\]\]\s*$','',l) for l in lines]
open(f'{T}/toc-tree-mipham.md','w',encoding='utf-8').write(head+'\n'.join(plain)+'\n')
num=[l for l in plain if re.match(r'\s*\* \d',l)]
print('numbered',len(num),'all lines',len(plain),'no-anchor',sum('[[?]]' in l for l in lines),'maxdepth',max(l.split()[1].strip('.').count('.')+1 for l in num))
