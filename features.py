"""Parse locally. No network requests or DNS lookups."""
import re
from ipaddress import ip_address
from urllib.parse import urlsplit

def extract(url):
    url = url.strip()
    if not url or len(url)>4096 or re.search(r'[\s\\\x00-\x1f\x7f]', url):
        raise ValueError
    if '://' not in url:
        url = 'https://' + url
    u = urlsplit(url)
    if u.scheme not in ('http','https') or not u.hostname or u.port == 0:
        raise ValueError
    host = u.hostname.rstrip('.').encode('idna').decode().lower()
    try:
        host = str(ip_address(host))
        ip = True
    except ValueError:
        ip = False
        if len(host)>253 or '.' not in host or host.split('.')[-1].isdigit():
            raise ValueError
        if any(not re.fullmatch('[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?', x)
               for x in host.split('.')):
            raise ValueError
    # Reduce shortcuts caused by collection practices in PhiUSIIL.
    name = host.removeprefix('www.')
    parts = name.split('.')
    digits = sum(c.isdigit() for c in name)
    flags = {
        'IP address as host': ip,
        'Long host (24+ characters)': len(name)>=24,
        'Four or more host labels': len(parts)>=4,
        'Hyphen in host': '-' in name,
        'Three or more digits': digits>=3,
        'Internationalized host encoding': 'xn--' in name,
        'Account or payment terms': bool(re.search('login|secure|verify|account|wallet|update|payment|signin|confirm|password|reward',name)),
        'Hosted site suffix': name.endswith(('.weebly.com','.web.app','.pages.dev','.blogspot.com','.wixsite.com','.firebaseapp.com','.github.io','.netlify.app')),
        'Long individual label': max(map(len,parts))>=18,
        'Five consecutive consonants': bool(re.search('[b-df-hj-np-tv-z]{5}',name)),
        'Long top-level suffix': len(parts[-1])>=5,
        'Selected domain endings': parts[-1] in {'xyz','top','tk','ml','cf','gq','ga','click','icu','buzz','site','live','online','shop'}
    }
    notes = []
    if u.username is not None:
        notes.append('User information appears before @. Check the actual host carefully.')
    if u.scheme == 'http':
        notes.append('This address specifies unencrypted HTTP.')
    if re.search(r'https?://', u.path + u.query, re.I):
        notes.append('Another address is embedded in the link.')
    return host, flags, notes
