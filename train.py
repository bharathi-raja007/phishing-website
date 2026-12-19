import csv, gzip, json, zlib
from features import extract
from prediction import fit, classify

def train():
    test=[]
    counts=[0,0]
    def training_rows():
        with gzip.open('dataset/urls.csv.gz','rt',encoding='utf8',newline='') as f:
            for row in csv.DictReader(f):
                host,flags,_=extract(row['url'])
                y={'legitimate':0,'phishing':1}[row['label']]
                if zlib.crc32(host.removeprefix('www.').encode())%5==0:
                    test.append((flags,y))
                else:
                    counts[y]+=1
                    yield flags,y
    model=fit(training_rows())
    matrix=[[0,0],[0,0]]
    for flags,y in test:
        matrix[y][classify(model,flags)]+=1
    (tn,fp),(fn,tp)=matrix
    report=dict(training=sum(counts),testing=len(test),tn=tn,fp=fp,fn=fn,tp=tp,
        accuracy=(tp+tn)/len(test),precision=tp/max(1,tp+fp),recall=tp/(tp+fn),
        f1=2*tp/(2*tp+fp+fn))
    print(report)
    with open('model.json','w') as f:
        json.dump(dict(model=model,report=report),f,indent=2)

if __name__=='__main__':
    train()
