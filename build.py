"""Build index.html and regional archive pages from site/archive/YYYY-MM-DD.html (run by GitHub Actions)."""
import re, glob, os
S = 'site'
SITE = '能源数字化的每日简报'
TABS = [('今日简报', 'index.html'), ('往期欧洲简报', 'europe.html'), ('往期亚太简报', 'apac.html'),
        ('往期澳新简报', 'anz.html'), ('往期中东非简报', 'mea.html')]
REGION_OF = {'europe.html': '欧洲', 'apac.html': '亚太', 'anz.html': '澳新', 'mea.html': '中东非'}
ORDER = ['欧洲', '亚太', '澳新', '中东非', '拉美', '全球 / 其他']

def nav(cur, prefix=''):
    return '<nav class="tabs">' + ''.join(
        f'<a href="{prefix}{h}"{" aria-current=\"page\"" if h == cur else ""}>{l}</a>' for l, h in TABS) + '</nav>'

def page(title, cur, prefix, content):
    return (f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>'
            f'<link rel="stylesheet" href="{prefix}style.css"></head><body>\n'
            f'<div class="wrap"><header><p class="site">{SITE}</p>{nav(cur, prefix)}</header>\n'
            f'<main>{content}</main>\n<footer>事实部分来自所列来源；"【分析】"为编者观点。由 Claude 定时检索整理，保留近 7 天。</footer>'
            f'</div></body></html>')

def parse(path):
    s = open(path, encoding='utf-8').read()
    main = re.search(r'<main>(.*)</main>', s, re.S).group(1)
    note = re.search(r'<p class="note">.*?</p>', main, re.S)
    parts = re.split(r'<h2 class="region">(.*?)</h2>', main)
    items = []
    for i in range(1, len(parts), 2):
        for a in re.findall(r'<article>.*?</article>', parts[i + 1], re.S):
            items.append((parts[i], a))
    return (note.group(0) if note else ''), items

def nav_fix(path):
    # keep archive pages' nav in sync: ../ prefix, no aria-current
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'<nav class="tabs">.*?</nav>', nav(None, '../'), s, flags=re.S)
    open(path, 'w', encoding='utf-8').write(s)

days = sorted((os.path.basename(p)[:-5] for p in glob.glob(f'{S}/archive/2*.html')), reverse=True)[:7]
data = {d: parse(f'{S}/archive/{d}.html') for d in days}
for d in days: nav_fix(f'{S}/archive/{d}.html')

today = days[0]
note, items = data[today]
c = [f'<div class="hero"><span class="date">{today}</span><h1>今日简报 · {len(items)} 条</h1></div>', note]
for r in ORDER:
    rs = [a for g, a in items if g == r]
    if rs: c += [f'<h2 class="region">{r}</h2>'] + rs
c.append('<h2 class="region">往期全文</h2><ul class="days">' + ''.join(
    f'<li><a href="archive/{d}.html">{d}</a> · {len(data[d][1])} 条</li>' for d in days[1:]) + '</ul>')
open(f'{S}/index.html', 'w', encoding='utf-8').write(page(SITE, 'index.html', '', '\n'.join(c)))

for lab, href in TABS[1:]:
    r = REGION_OF[href]
    c = [f'<div class="hero"><h1>{lab}</h1><p class="sub">近 7 天往期中的{r}条目，按日期倒序；今日内容见"今日简报"。</p></div>']
    for d in days[1:]:
        rs = [a for g, a in data[d][1] if g == r]
        c.append(f'<h2 class="region"><a href="archive/{d}.html">{d}</a></h2>')
        c += rs or ['<p class="empty">本期无值得收录的新稿。</p>']
    open(f'{S}/{href}', 'w', encoding='utf-8').write(page(f'{lab} · {SITE}', href, '', '\n'.join(c)))
print('built', days)
