"""Optional rebuild of the bundled dataset from the original UCI CSV."""
import sys, csv, gzip
from features import extract

def prepare(path):
    seen={}
    with open(path,encoding='utf-8-sig',newline='') as f:
        for row in csv.DictReader(f):
            url=row['URL'].strip()
            try:
                extract(url)
            except ValueError:
                continue
            label={'0':'phishing','1':'legitimate'}[row['label']]
            if url in seen and seen[url]!=label:
                label=None
            seen[url]=label
    with gzip.open('dataset/urls.csv.gz','wt',encoding='utf8',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['url','label'])
        for url,label in seen.items():
            if label:
                writer.writerow([url,label])

if __name__=='__main__':
    prepare(sys.argv[1])
