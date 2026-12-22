# E-mail (markdown) -> HTML s tabulkami zarovnanými doleva pro vložení do Outlooku. Použití: python3 nastroje/email-do-html.py email.md > email.html
import re,html,sys
src=open(sys.argv[1]).read().strip()
inl=lambda t:re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',html.escape(t,quote=False))
out=[]
for block in re.split(r'\n\s*\n',src):
    L=block.split('\n')
    if L[0].startswith('|'):
        rows=[[c.strip() for c in l.strip('|').split('|')] for l in L if not re.fullmatch(r'[|:\- ]+',l)]
        t='<table cellpadding="6" style="border-collapse:collapse">'
        for i,r in enumerate(rows):
            tag='th' if i==0 else 'td'
            t+='<tr>'+''.join(f'<{tag} align="left" style="text-align:left">{inl(c)}</{tag}>' for c in r)+'</tr>'
        out.append(t+'</table>')
    elif L[0].startswith('- ') or re.match(r'\d+\. ',L[0]):
        tag='ul' if L[0].startswith('- ') else 'ol'
        out.append(f'<{tag}>'+''.join('<li>'+inl(re.sub(r'^(- |\d+\. )','',l))+'</li>' for l in L)+f'</{tag}>')
    else: out.append('<p>'+inl(' '.join(L))+'</p>')
print('<!doctype html><meta charset="utf-8"><body style="font-family:Calibri,sans-serif;font-size:11pt">\n'+'\n'.join(out))
