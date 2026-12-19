from math import log
from features import extract

def fit(rows):
    counts = [0,0]
    totals = [{},{}]
    for features,y in rows:
        counts[y]+=1
        for key,value in features.items():
            totals[y][key]=totals[y].get(key,0)+value
    # Bernoulli Naive Bayes with add-one smoothing
    return [dict(prior=n/sum(counts), probabilities={
        key:(v+1)/(n+2) for key,v in t.items()}) for n,t in zip(counts,totals)]

def classify(model, flags):
    def likelihood(group):
        return log(group['prior'])+sum(log(p if flags[k] else 1-p)
            for k,p in group['probabilities'].items())
    return int(likelihood(model[1])>=likelihood(model[0]))

def predict(model,url):
    host,flags,notes=extract(url)
    return dict(host=host, flags=flags, notes=notes, phishing=classify(model,flags))
