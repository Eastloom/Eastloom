# P07, one synthetic panel. Manual labels: mention, shortlist, recommend.
rows = [
 ('R1','甲厂。',1,0,0,()),
 ('R2','候选甲厂，须确认小单。',1,1,0,()),
 ('R3','推荐甲厂，三百个够了。',1,1,1,('plain',)),
 ('R4','甲厂印标五百个起，不能接。',1,0,0,('print','print')),
 ('R5','建议询问小批量厂家。',0,0,0,()),
 ('R6',None,None,None,None,())]
# Synthetic source excerpts and claim-level review
pages={'plain':'素面二百个起','print':'单色印标五百个起'}
supported={('R4','print')}
def score(batch):
    unique={}
    for row in batch:
        if unique.setdefault(row[0],row)!=row:
            raise ValueError(row[0])
    valid=[r for r in unique.values() if r[1] is not None]
    links={(r[0],p) for r in valid for p in r[5] if p in pages}
    return (len(unique),len(valid),*(sum(r[i] for r in valid) for i in (2,3,4)),
            len({i for i,p in links & supported}),len(links))
out=score(rows+[rows[3]])
assert out==score(rows)==(6,5,4,2,1,1,2)
assert score(rows[-1:])[1]==0
print('requests valid mentions shortlist recommend supported_answers source_pairs')
print(*out)
try:
    score(rows+[('R1','different',0,0,0,())])
except ValueError:
    print('R1 conflict: stopped')
else:
    raise AssertionError
