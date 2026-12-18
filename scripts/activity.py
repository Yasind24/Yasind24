"""Refresh profile SVGs with public GitHub data. Requires gh and Python 3."""
import json, random, subprocess, math
from pathlib import Path
from html import escape
from datetime import date

def api(*args):
    return json.loads(subprocess.check_output(['gh','api',*args]))

def get_data():
    query='''query { user(login:"Yasind24") {
      contributionsCollection { contributionCalendar { weeks { contributionDays {date contributionCount} } } }
    }}'''
    weeks=api('graphql','-f','query='+query)['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
    repos=sum(api('--paginate','--slurp','users/Yasind24/repos?type=owner&per_page=100'),[])
    return weeks,[r for r in repos if not r['private']]

def render(weeks,repos):
    counts=[sum(d['contributionCount'] for d in w['contributionDays']) for w in weeks]
    assert 52<=len(counts)<=54 and repos
    asof=date.fromisoformat(weeks[-1]['contributionDays'][-1]['date'])
    navy='#091d33'
    pale='#ffedc3'
    teal='#7bddcf'
    a=['''<defs>
    <linearGradient id="dusk" x2="0" y2="1"><stop stop-color="#091d33"/><stop offset=".57" stop-color="#215273"/><stop offset=".9" stop-color="#b86b67"/><stop offset="1" stop-color="#ffbf80"/></linearGradient>
    <pattern id="windows" width="5" height="6" patternUnits="userSpaceOnUse"><rect width="3" height="3" fill="#31526a"/></pattern>
    </defs>
    <style>@media (prefers-reduced-motion:no-preference){.light{animation:glow 5s alternate infinite ease-in-out}@keyframes glow{from{opacity:.52}to{opacity:1}}}</style>''']
    def box(x,y,w,h,c,extra=''):
        a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>')
    def text(x,y,s,size,c,anchor='start'):
        a.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Arial,sans-serif" font-size="{size}" fill="{c}">{escape(str(s))}</text>')
    def save(name,h,title):
        Path('assets/'+name+'.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img"><title>{title}</title>'+''.join(a)+'</svg>\n')
    box(0,0,1200,320,navy)
    box(0,0,1200,252,'url(#dusk)')
    r=random.Random(61)
    for _ in range(130):
        box(r.randrange(1200),r.randrange(80,210),2,2,'#9cbfc6')
    text(32,51,f'{sum(counts):,} contributions',32,pale)
    text(1168,50,asof.strftime('Past year   /   %d %b %Y'),20,teal,'end')
    a.append('<circle cx="903" cy="130" r="34" fill="#ffe5aa"/>')
    for x in range(0,1200,12):
        box(x,r.randrange(149,243),r.randrange(12,34),110,'#294358')
    box(0,252,1200,68,navy)
    for i,c in enumerate(counts):
        x=round(20+i*1160/len(counts))
        h=r.randrange(27,94) if not c else 90+round(86*math.log1p(c)/math.log1p(max(counts)))
        y=252-h
        box(x,y,20,h,navy)
        box(x+4,y-5,12,6,navy)
        box(x+3,y+5,14,h-5,'url(#windows)')
        if c:
            box(x+9,y-13,2,10,navy)
            box(x+8,y-15,4,4,'#ff896d')
            lit=min(3*((h-8)//6),round(12*math.sqrt(c)))
            for j in r.sample(range(3*((h-8)//6)),lit):
                box(x+3+j%3*5,y+6+j//3*6,4,4,'#ffda81',f'class="light" style="animation-delay:-{j%8}s"')
            for j in range(4):
                box(x+r.randrange(7),255+4*j,r.randrange(4,15),2,'#cb9263',f'opacity="{.8-j*.2:.1f}"')
        if i%9==0:
            d=date.fromisoformat(weeks[i]['contributionDays'][0]['date'])
            text(x,301,d.strftime('%b %y'),18,'#acd3da')
    text(1170,301,'Now',18,teal,'end')
    save('skyline',320,f'{sum(counts)} contributions over the past year. Weekly counts from oldest to newest: '+', '.join(map(str,counts)))
    own=[repo for repo in repos if not repo['fork']]
    langs=sorted({repo['language'] for repo in own if repo['language']})
    recent=sorted([repo for repo in own if repo['name'].lower()!='yasind24'],key=lambda repo:repo['pushed_at'],reverse=True)[:3]
    for theme,bg,fg,accent in [('light','#eef5f6',navy,'#11665f'),('dark','#112b40',pale,teal)]:
        a=[]
        box(0,0,1200,184,bg)
        for x,k,v in [(30,'PUBLIC REPOS',len(repos)),(277,'STARS EARNED',sum(repo['stargazers_count'] for repo in own)),(520,'ACTIVE DAYS',sum(d['contributionCount']>0 for w in weeks for d in w['contributionDays']))]:
            text(x,39,k,18,accent)
            text(x,94,v,42,fg)
        text(30,149,'Primary languages   /   '+'  ·  '.join(langs[:5]),21,fg)
        text(790,39,'RECENT PUSHES',18,accent)
        for i,repo in enumerate(recent):
            text(790,75+35*i,repo['name'][:23],21,fg)
            text(1170,75+35*i,date.fromisoformat(repo['pushed_at'][:10]).strftime('%d %b'),19,accent,'end')
        save('stats-'+theme,184,'Public repositories, stars, active days over the past year, primary languages and recent pushes')

if __name__=='__main__':
    render(*get_data())
