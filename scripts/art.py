"""Draw the coastal scenes and career milestones as standalone SVG images."""
from pathlib import Path
from math import sin,cos,pi
import random

def svg(h,body,title):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {h}" width="1200" height="{h}" role="img">
<title>{title}</title>
<style>
text{{font-family:Arial,sans-serif;fill:#fff5dd}}
.small{{font: bold 16px monospace;letter-spacing:3px;fill:#81e2d9}}
@media (prefers-reduced-motion:no-preference){{
.spark{{animation:pulse 6s ease-in-out infinite alternate}}
.flow{{animation:flow 12s linear infinite}}
@keyframes pulse{{from{{opacity:.25}}to{{opacity:1}}}}
@keyframes flow{{to{{stroke-dashoffset:-200}}}}
}}
</style>
<defs>
<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#10233f"/><stop offset=".44" stop-color="#226078"/><stop offset=".77" stop-color="#f78563"/><stop offset="1" stop-color="#ffd997"/></linearGradient>
<linearGradient id="shade"><stop stop-color="#091c32"/><stop offset=".45" stop-color="#091c32" stop-opacity=".96"/><stop offset=".69" stop-color="#091c32" stop-opacity="0"/></linearGradient>
<linearGradient id="sea" x2="0" y2="1"><stop stop-color="#38798a"/><stop offset="1" stop-color="#071b33"/></linearGradient>
<radialGradient id="halo"><stop stop-color="#ffca80" stop-opacity=".8"/><stop offset="1" stop-color="#ff8d4a" stop-opacity="0"/></radialGradient>
</defs>
{body}
</svg>'''

def rect(x,y,w,h,c,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'
def dot(x,y,r,c,extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def path(d,c,extra=''):
    return f'<path d="{d}" fill="{c}" {extra}/>'
def line(d,c,w=1,extra=''):
    return path(d,'none',f'stroke="{c}" stroke-width="{w}" {extra}')
def label(x,y,t,size,extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" {extra}>{t}</text>'

ink='#091c32'
gold='#ffcd83'
mint='#86efe2'
def coast(y,sun):
    r=random.Random(53)
    a=rect(0,0,1200,y,'url(#sky)')
    for i in range(95):
        a+=dot(r.randrange(1200),r.randrange(int(y*.6)),r.choice([.6,1,1.3]),'#c5fefa',f'class="spark" style="animation-delay:-{i%10}s"')
    a+=dot(sun,y-42,173,'url(#halo)')+dot(sun,y-42,63,'#ffe1a0')
    for i in range(14):
        x=r.randrange(600,1200)
        a+=path(f'M{x} {r.randrange(y//2,y)}l{r.randrange(35,200)} -1 -34 3Z','#ffdeb7','opacity=".38"')
    for i in range(3):
        d=f'M0 {y}'
        for x in range(0,1240,28):
            d+=f'L{x} {int(y-33+12*i+13*sin(x/64+i)+r.randrange(14))}'
        a+=path(d+f'V{y}Z',['#86566a','#424865','#183753'][i])
    a+=rect(0,y,1200,120,'url(#sea)')
    for i in range(165):
        a+=rect(r.randrange(1200),y+r.randrange(104),r.randrange(5,65),1,'#76bdbf','opacity=".35"')
    for i in range(42):
        a+=rect(sun+r.randrange(-58,42),y+int((i/5)**2),r.randrange(6,52),1.6,gold,f'class="spark" style="animation-delay:-{i%9}s"')
    return a

def city(start,end,y):
    r=random.Random(21)
    a=''
    for x in range(start,end,15):
        h=r.randrange(10,55)
        a+=rect(x,y-h,r.randrange(15,31),h,ink)
        if h>40:a+=rect(x+5,y-h-6,8,7,ink)
        for j in range(5,h,7):
            a+=rect(x+r.randrange(2,12),y-j,r.randrange(2,6),2,r.choice([gold,mint]),f'class="spark" style="animation-delay:-{x%13}s"')
    return a

def tower(x,y,s):
    a=f'<g transform="translate({x} {y}) scale({s})" stroke-linejoin="round">'
    a+=line('M-30 0L-10 -100 -9 -152 0 -200 9 -152 10 -100 30 0M-20 -50L30 0M20 -50L-30 0M-10 -100L20 -50H-20L10 -100M-10 -100L10 -125H-10L10 -152H-10L10 -125M-10 -125L10 -100',ink,4)
    for y in [-150,-100]:
        a+=line(f'M-44 {y}l37 -12h14l37 12Z M-42 {y}v11 M42 {y}v11',ink,4)
    return a+'</g>'

a=coast(263,970)+city(1020,1200,264)
a+=path('M0 210L410 211 624 238 689 264 770 269 819 283 638 303 751 311 892 360H0Z',ink)
a+=tower(640,263,1)+tower(782,275,.55)
for y in [124,174]:
    for dx in [-42,42]:
        a+=line(f'M300 {y-47}Q492 {y+66} {640+dx} {y}Q715 {y+87} {782+dx*.55} {275+(y-263)*.55}Q897 285 1030 241',ink,1.5)
for d in ['M715 172L804 110 887 143 982 68 1084 100 1199 31','M804 110L901 48 982 68 1037 167 1084 100 1199 155','M901 48L887 143 1037 167 1199 155']:
    a+=line(d,mint,1,'opacity=".52"')+line(d,'#edffff',2,'class="flow" stroke-dasharray="5 195"')
for i,(x,y) in enumerate([(804,110),(887,143),(982,68),(1084,100),(901,48),(1037,167)]):
    a+=dot(x,y,12,mint,'opacity=".16"')+dot(x,y,5,'#dafffb',f'class="spark" style="animation-delay:-{i*2}s"')
a+=rect(0,0,1200,360,'url(#shade)')
a+=label(58,79,'CHENNAI, INDIA   /   13.08° N',16,'class="small"')
a+=label(54,170,'Mohamed Yasin',74,'style="font-family:Georgia,serif;letter-spacing:-2px"')
a+=label(58,224,'AI transformation in Energy &amp; Utilities',27)+rect(59,264,52,3,gold)
a+=label(58,310,'I build what I advise on.',24,'style="fill:#9de5df"')
Path('assets/coast.svg').write_text(svg(360,a,'Mohamed Yasin • Energy and Utilities • Chennai'))

a=coast(180,823)+city(0,555,181)
a+=path('M0 172Q241 181 352 200T673 210L749 217Q420 220 629 240L875 268H0Z',ink)
a+=path('M1200 198L1128 193 1090 198 1019 196 961 217 1200 237Z',ink)
a+='<g transform="translate(1060 0)">'
a+=path('M-23 202L-14 69H14L23 202Z','#fce4be')+path('M-15 81H15L17 108H-17ZM-19 139H19L21 168H-21Z','#e05b45')
# Project one horizontal revolution onto the coastline. At a quarter
# turn the lantern faces the viewer, at three quarters it faces away.
a+='''<defs>
<linearGradient id="shaft" x1="1" x2="0">
<stop stop-color="#fffad0" stop-opacity=".94"/>
<stop offset=".42" stop-color="#ffe7a1" stop-opacity=".42"/>
<stop offset="1" stop-color="#ffe7a1" stop-opacity="0"/>
</linearGradient>
<radialGradient id="flare">
<stop stop-color="#fffde7"/><stop offset=".14" stop-color="#fff2a5" stop-opacity=".85"/>
<stop offset="1" stop-color="#ffcc69" stop-opacity="0"/>
</radialGradient></defs>
<style>
.beacon{opacity:.12}
@media (prefers-reduced-motion:no-preference){
.sweep{animation:revolve 9s linear infinite}
.beacon{animation:face 9s linear infinite}
@keyframes face{0%,50%,100%{opacity:.12}18%,32%{opacity:.32}25%{opacity:1}75%{opacity:0}}
@keyframes revolve{
'''
for step in range(51):
    angle=2*pi*step/50
    a+=f'{2*step}%{{transform:scaleX({cos(angle):.4f}) skewY({-6*sin(angle):.3f}deg);opacity:{.64+.34*sin(angle):.3f}}}\n'
a+='}}</style><g transform="translate(0 50)"><g class="sweep">'
a+=path('M0 -5L-575 -53V53L0 5Z','url(#shaft)')
a+=path('M0 -2L-525 -17V17L0 2Z','url(#shaft)','opacity=".58"')+'</g></g>'
a+=rect(-23,62,46,8,ink)+rect(-13,38,26,24,gold)+path('M-19 38L0 23 19 38Z',ink)+rect(-1,12,2,17,ink)
a+=dot(0,50,38,'url(#halo)')+dot(0,50,8,'#fffde9')+dot(0,50,85,'url(#flare)','class="beacon"')+'</g>'
a+=rect(0,0,1200,268,'url(#shade)')+label(56,110,'Built with curiosity,',46,'style="font-family:Georgia,serif"')+label(56,166,'from Chennai, India.',46,'style="font-family:Georgia,serif;fill:#ffcf92"')
Path('assets/marina.svg').write_text(svg(268,a,'Marina Beach and Chennai lighthouse at dusk'))

icons=[
'M0 -28V28M-28 0H28M-20 -20L20 20M-20 20L20 -20',
'M-32 13H32M-21 26V-24M21 26V-24M-32 5Q-22 3 -21 -19Q0 26 21 -19Q23 2 32 5M-13 13V-4M13 13V-4',
'M-33 -8L0 -24 33 -8 0 8ZM-20 0V15Q0 28 20 15V0M32 -7V13',
'M-27 22V-17H27V22ZM-16 10L-4 -2 4 3 16 -9M-9 22L-15 30M9 22L15 30',
'M-24 -14L0 -28 24 -14V14L0 28 -24 14ZM0 -28V28M-24 -14L24 14M-24 14L24 -14']
a=rect(0,0,1200,222,'#10283e')+line('M120 81H1080','#3f737d',2)
for i,(first,last) in enumerate([('Mechanical','engineering'),('Infrastructure','consulting'),('MBA','SPJIMR'),('Management','consulting'),('AI-native','transformation')]):
    x=120+i*240
    a+=dot(x,81,50,'#15394c','stroke="#397080" stroke-width="2"')
    a+=f'<g transform="translate({x} 81)" stroke-linecap="round" stroke-linejoin="round">'+line(icons[i],mint,4)
    if i==0:a+=dot(0,0,22,'#15394c','stroke="#86efe2" stroke-width="4"')+dot(0,0,8,gold)
    if i==4:
        for j in range(6):a+=dot(round(28*sin(pi*j/3)),round(28*cos(pi*j/3)),5,gold)
    a+='</g>'+label(x,166,first,23,'text-anchor="middle"')+label(x,194,last,21,'text-anchor="middle" style="fill:#93dad6"')
Path('assets/path.svg').write_text(svg(222,a,'From mechanical engineering to AI transformation'))
