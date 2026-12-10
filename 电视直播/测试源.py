import urllib.request, concurrent.futures, ssl

SRC = r'D:\电视直播\iptvorg-cn.m3u'
text = open(SRC, encoding='utf-8-sig').read().splitlines()
items = []
name = ''
for line in text:
    line = line.strip()
    if line.startswith('#EXTINF'):
        name = line.rsplit(',', 1)[-1]
    elif line.startswith('http') and name:
        items.append((name, line))
        name = ''

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
UA = {'User-Agent': 'Mozilla/5.0'}

def test(item):
    name, url = item
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=8, context=ctx) as r:
            body = r.read(2048).decode('utf-8', 'ignore')
            ok = r.status == 200 and ('#EXTM3U' in body or '#EXTINF' in body)
            return (name, url, r.status, ok)
    except Exception as e:
        return (name, url, 0, False)

with concurrent.futures.ThreadPoolExecutor(max_workers=24) as ex:
    results = list(ex.map(test, items))

good = [r for r in results if r[3]]
out = []
out.append(f'总数 {len(items)} 可用 {len(good)}')
out.append('=== 可用 ===')
for name, url, st, ok in good:
    out.append(f'OK | {name} | {st} | {url}')
open(r'D:\电视直播\测试结果.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('done total=%d good=%d' % (len(items), len(good)))
