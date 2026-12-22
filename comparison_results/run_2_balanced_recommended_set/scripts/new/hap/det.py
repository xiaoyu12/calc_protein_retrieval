from look import *
def t(a): return re.sub(r'^\S+ ','',SP[a][-1]).split(' OS=')[0][:52] if a in SP else 'NOHIT'
def show(pred,n=14,lab=''):
    v=[a for a in R if pred(R[a])]; print('##',lab,len(v),Counter(';'.join(sorted(filter(None,R[a]['Pfam'].split(';')))) for a in v).most_common(7))
    for a in v[:n]: s=SP.get(a); print('  ',a,R[a]['Protein names'][:40],R[a]['Length'],'|',t(a),s and (s[1],'aln',s[2],'slen',s[4],s[5]),'|',R[a]['Organism'][:12])
m=lambda x:(lambda r:x in r['markers'])
show(m('PTHR13800'),12,'TRPM'); show(m('PTHR10582'),8,'TRPV'); show(m('PTHR10117'),6,'TRPC'); show(m('PF27546'),25,'iCA'); show(m('PF07856'),14,'ORAI'); show(m('PF02714'),19,'OSCA'); show(lambda r:'PTHR13018' in r['markers'] and 'PF02714' not in r['markers'],4,'OSCA noPfam'); show(m('PTHR31735'),12,'STIMATE'); show(m('PTHR21706'),5,'TMEM65'); show(m('PTHR45638'),36,'CNGC'); show(m('PTHR45628'),12,'CaV')
