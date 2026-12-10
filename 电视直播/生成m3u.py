# -*- coding: utf-8 -*-
"""把实测可用的源整理成 m3u，同时写局域网和网盘两份。"""
import os, re

SRC = r'D:\电视直播\测试结果.txt'
OUTS = [r'D:\电视直播\live.m3u', r'D:\电视直播\网盘同步\live.m3u']

lines = open(SRC, encoding='utf-8').read().splitlines()
entries = []
for ln in lines:
    if ln.startswith('OK |'):
        parts = ln.split(' | ', 3)
        if len(parts) == 4:
            _, name, st, url = parts
            entries.append((name.strip(), url.strip()))

# 中文名映射（常见频道）
CN = {
    'CCTV-1 (720p)': 'CCTV-1 综合',
    'CCTV-2 (720p)': 'CCTV-2 财经',
    'CCTV-3 (720p)': 'CCTV-3 综艺',
    'CCTV-7 (720p)': 'CCTV-7 国防军事',
    'CCTV-8 (720p)': 'CCTV-8 电视剧',
    'CCTV-8K HD (1080p)': 'CCTV-8K 超高清',
    'CCTV-9 (576i)': 'CCTV-9 纪录',
    'CCTV-10 (720p)': 'CCTV-10 科教',
    'CCTV-11 (720p)': 'CCTV-11 戏曲',
    'CCTV-12 (720p)': 'CCTV-12 社会与法',
    'CCTV-13 (720p)': 'CCTV-13 新闻',
    'CCTV-14 HD (1080p)': 'CCTV-14 少儿',
    'CCTV-15 (720p)': 'CCTV-15 音乐',
    'CCTV-16 HD (1080p)': 'CCTV-16 奥林匹克',
    'CCTV-17 HD (1080p)': 'CCTV-17 农业农村',
    'Hunan TV (2160p)': '湖南卫视 4K',
    'Zhejiang International Channel': '浙江卫视国际',
    'Anhui TV (1080p)': '安徽卫视',
    'Hebei TV (2160p)': '河北卫视 4K',
    'Fujian Straits TV': '福建海峡卫视',
}

# 央视排前，其余按原名
def sort_key(e):
    n = e[0]
    if n.startswith('CCTV-'):
        m = re.match(r'CCTV-(\d+)', n)
        if m:  # 带频道号的 CCTV-1/2/... 优先
            return (0, int(m.group(1)))
        return (2, n)  # CCTV-xxx 文字频道靠后
    return (1, n)

entries.sort(key=sort_key)
lines_out = ['#EXTM3U', '# 更新时间见下方注释，源失效时叫我重新抓', '# 共 %d 个实测可用源' % len(entries), '']
for name, url in entries:
    disp = CN.get(name, name)
    lines_out.append('#EXTINF:-1,%s' % disp)
    lines_out.append(url)

content = '\n'.join(lines_out) + '\n'
for p in OUTS:
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(content)
    print('written', p, len(content), 'bytes', len(entries), 'channels')
