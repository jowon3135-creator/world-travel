"""Run with Python 3 and jsonschema 4.x. This checks the design, not live gameplay."""
from pathlib import Path
from copy import deepcopy
import json
from jsonschema import Draft202012Validator
def read(name):
    return json.loads(Path(__file__).with_name(name+'.json').read_text(encoding='utf-8'))
schema=read('progress.schema')
catalog=read('catalog.example')
sample=read('progress.example')
Draft202012Validator.check_schema(schema)
validator=Draft202012Validator(schema)
scenes=catalog['scenes']

def check(state):
    if not validator.is_valid(state) or state['catalogVersion']!=catalog['catalogVersion']:
        return False
    if state['plan']:
        p=state['plan']
        if (p['next'] is None)!=(p['carrier'] is None):
            return False
    seen=set()
    for leg in state['journeys']:
        if leg['id'] in seen or leg['origin']==leg['destination']:
            return False
        seen.add(leg['id'])
    orders=[]
    for collection in ['journal','photos','souvenirs']:
        orders.extend(entry['order'] for entry in state[collection].values() if entry['order'])
    if len(orders)!=len(set(orders)):
        return False
    for fact,entry in state['journal'].items():
        if fact not in catalog['facts'] or entry['npc'] not in state['met']:
            return False
        if not any(source.rsplit('.',1)[0]==entry['npc'] for source in catalog['facts'][fact]['sources']):
            return False
    if not set(state['activities']).issubset(scenes):
        return False
    for field,key in [('photos','photo'),('souvenirs','souvenir')]:
        allowed={scenes[a][key]:scenes[a]['places'] for a in state['activities']}
        for name,item in state[field].items():
            if item['place'] not in allowed.get(name,[]):
                return False
            if field=='photos' and item['avatar']!=state['avatar']:
                return False
    return True

def complete(state,action,shown):
    # Simulate one completion and an optional first successful draw.
    v=scenes[action]
    if action not in state['activities']:
        state['activities'].append(action)
    for name,k in [('souvenirs',v['souvenir']),('photos',v['photo'] if shown else None)]:
        if not k or k in state[name]:
            continue
        order=1+max([0]+[e['order'] for f in ('journal','photos','souvenirs') for e in state[f].values()])
        entry={'place':v['places'][0],'order':order}
        if name=='photos':
            entry['avatar']=state['avatar']
        state[name][k]=entry

if __name__=='__main__':
    assert check(sample)
    assert len(scenes)==len({v['photo'] for v in scenes.values()})==15
    for avatar in ['boy','girl']:
        s=deepcopy(sample)
        s.update(avatar=avatar,photos={},souvenirs={},activities=[])
        for a,v in scenes.items():
            complete(s,a,False)
            assert v['photo'] not in s['photos'] and check(s)
            if v['souvenir']:
                assert v['souvenir'] in s['souvenirs']
            complete(s,a,True)
            snapshot=deepcopy(s)
            complete(s,a,True)
            assert snapshot==s and check(s)
        assert len(s['photos'])==15 and len(s['souvenirs'])==3
    invalid=[]
    for field,value in [('travelerCode','test'),('schemaVersion',2),('favorites',['JP','JP']),('activities',[]),('met',[]),('avatar','boy')]:
        invalid.append(dict(sample,**{field:value}))
    s=deepcopy(sample)
    s['journeys'][1]['id']=s['journeys'][0]['id']
    invalid.append(s)
    s=deepcopy(sample)
    s['photos']['photo.jp.matcha']['place']='place.jp.lake'
    invalid.append(s)
    assert not any(map(check,invalid))
    print('OK: example, 30 avatar/scene combinations, 8 rejected records')
