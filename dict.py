studentdata={'id1':{'name': ['john'], 'class': ['VI'], 'subj': ['art,physics,chemistry']},
'id2': {'name': ['1x1x1x1'], 'class': ['VI'], 'subj': ['computer science,physics,biology']},
'id3': {'name': ['jane'], 'class': ['VI'], 'subj': ['art,PE,chemistry']},
'id4': {'name': ['john'], 'class': ['VI'], 'subj': ['art,physics,chemistry']}}

result={}
for key,val in studentdata.items():
    if val not in result.values():
        result[key]=val

print(result)