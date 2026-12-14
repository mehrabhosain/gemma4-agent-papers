import json,sys,glob
sys.path.insert(0,'.')
import analyze as A
for m in ['gemma-4-e4b-it','gemma-4-e2b-it']:
    recs=[json.loads(l) for f in sorted(glob.glob(f'runs2/{m}/seed*.jsonl')) for l in open(f,encoding='utf8')]
    clean=[r for r in recs if not any(a.get('truncated') for a in r['attempts']) and not r.get('review_truncated')]
    print(m, 'all',len(recs),'no truncation anywhere',len(clean))
    for pol in ['G0 self-claim PASS','G1 author evidence','G2 evidence + repair','G3 repair + reviewer']:
        f=A.POLICIES[pol]
        for name,rs in [('all',recs),('clean',clean)]:
            acc=[f(r) for r in rs]; n=len(rs)
            y=sum(1 for a,h in acc if a and h); fa=sum(1 for a,h in acc if a and not h)
            print(f'  {pol:24s} {name:5s} yield {100*y/n:5.1f} FA {100*fa/n:5.1f} prec {y/max(1,y+fa):.3f}')
