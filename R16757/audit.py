"""Replay the protocol from user actions and check all linked files without a server."""
import json,csv,platform
from pathlib import Path
r=Path(__file__).resolve().parent
def rows(p):
    with (r/p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
ver,=rows('versions.csv')
entries=[json.loads(x) for x in (r/'reviews.jsonl').read_text('utf8').splitlines()]
book={e['review_id']:e for e in entries}
idx=rows('index.csv')
runs=rows('repro/runs.csv')
html=(r/'index.html').read_text('utf8')
assert len(entries)==len(idx)==len(book)==8 and len(runs)==24
ids=set()
files=set()
nrecv=0
for e,row in zip(entries,idx):
    rid=e['review_id']
    assert rid==row['review_id'] and book[e['paired_review']]['paired_review']==rid
    assert e['comment'] in html and e['event_id']==row['event_id'] and (r/row['image']).is_file()
    assert len(e['runs'])==3
    for rec in e['runs']:
        log=rec['log']
        assert log in html and log not in files
        files.add(log)
        d=json.loads((r/log).read_text('utf8'))
        run,=[x for x in runs if x['room']==d['room']]
        assert run['review_id']==rid and run['actions']==d['keys']==e['actions']
        owner='A';online=set('AB');placed=[]
        assert len(d['server'])==1+len(d['keys'])
        for j,(k,x) in enumerate(zip('!'+d['keys'],d['server'])):
            assert x['seq']==j+1 and x['event_id'] not in ids
            ids.add(x['event_id'])
            for field in ['build_id','scene_id']:assert x[field]==e[field]==ver[field]==row[field]
            if j:
                assert x['server_ms']>=d['server'][j-1]['server_ms']
                who='A' if k in 'APxX' else 'B'
                assert x['actor']==who
                assert x['key']==('place' if k in 'AB' else 'pass' if k=='P' else 'drop' if k in 'xy' else 'join')
                if k in 'xy':
                    online.remove(who)
                    owner=next(iter(online))
                elif k in 'XY':online.add(who)
                elif k=='P' and owner=='A' and 'B' in online:owner='B'
                elif k in 'AB' and k==owner:placed.append(who)
            assert x['owner']==owner and x['placed']==placed and x['online']==sorted(online)
        assert run['expected']==owner+' / '+''.join(placed)
        if rec==e['runs'][0]:assert x['event_id']==e['event_id'] and x['server_ms']==e['event_ms']
        for w in 'AB':
            expected=[x for x in d['server'] if w in x['online']]
            assert len(expected)==len(d['clients'][w])
            for event,received in zip(expected,d['clients'][w]):
                assert all(received[k]==v for k,v in event.items())
                assert received['viewer']==w and received['received_ms']>=event['server_ms']
                nrecv+=1
        assert list(d['shots'])==[x['event_id'] for x in d['server'][-3:]]==rec['event_ids']
        for both in d['shots'].values():
            for w in 'AB':
                p='evidence/'+both[w]
                assert p in html and (r/p).read_bytes().startswith(b'\x89PNG') and p not in files
                files.add(p)
assert len(files)==168
print(platform.system(),platform.version(),platform.machine(),'Python',platform.python_version())
print(ver['build_id'],ver['scene_id'],'4 pairs | 8 reviews | 24 rooms | 48 clients')
print(len(ids),'server events |',nrecv,'online deliveries | 144 screenshots | 0 broken links')
print('Authority, disconnect, resync, placements and per-client event sequences | PASS')

