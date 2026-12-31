# Ubah data di bawah, lalu jalankan: python3 build.py
from html import escape
NAME="SIG4D3V"
ROLE="CYBER SECURITY // BLUE TEAM & PENTEST"
CITY="INDONESIA"
ABILITIES=[("Q","RECON","OSINT","Asset mapping"),("E","BREACH","Web pentest","OWASP Top 10"),
           ("C","SHIELD","Hardening","Linux & network"),("X","TRACE","Log analysis","Incident response")]
ARSENAL=[("RECON",["Nmap","Amass","Shodan"]),("WEB",["Burp Suite","ZAP","ffuf"]),
         ("NETWORK",["Wireshark","tcpdump","Suricata"]),("DEFENSE",["Splunk","Wazuh","YARA"]),
         ("CODE",["Python","Bash","Git"])]
QUESTS=[("ACTIVE","Latihan lab CTF dan menulis writeup"),("ACTIVE","Membangun home lab SIEM"),
        ("QUEUED","Persiapan sertifikasi keamanan")]
Y,C,R,BG,P,W="#fcee0a","#00f0ff","#ff003c","#0a0a0f","#14141d","#f2f2f2"

def t(x,y,s,size=14,fill=W,extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{escape(s)}</text>'
def cut(x,y,w,h,fill,stroke="none",k=16):
    return f'<path d="M{x} {y}H{x+w-k}L{x+w} {y+k}V{y+h}H{x+k}L{x} {y+h-k}Z" fill="{fill}" stroke="{stroke}"/>'
def save(name,h,body,w=900):
    css="text{font-family:'Consolas','Menlo',monospace;font-weight:700}.b{animation:b 1s steps(2) infinite}@keyframes b{50%{opacity:0}}.g{animation:g 3s steps(1) infinite}@keyframes g{0%,90%{transform:none;opacity:0}92%{transform:translate(6px,0);opacity:.8}96%{transform:translate(-5px,2px);opacity:.8}}.s{animation:s 4s linear infinite}@keyframes s{from{transform:translateY(0)}to{transform:translateY(HHpx)}}".replace("HH",str(h))
    css+=".m{stroke-dasharray:120 380;animation:m 3s linear infinite}@keyframes m{to{stroke-dashoffset:-1000}}.w{animation:w 4s linear infinite}@keyframes w{from{transform:translateX(-200px)}to{transform:translateX(1100px)}}.p{animation:p 2s ease-in-out infinite}@keyframes p{50%{opacity:.35}}"
    body+=f'<rect class="m" x="3" y="3" width="{w-6}" height="{h-6}" fill="none" stroke="{C}" stroke-width="3"/><rect class="w" x="0" y="0" width="70" height="{h}" fill="{C}" opacity=".08"/>'
    open(f"assets/{name}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><style>{css}</style>{body}</svg>')
def title(s): return f'<rect x="20" y="18" width="8" height="28" fill="{Y}"/>'+t(40,41,s,24,Y)

size=min(72,int(780/(len(NAME)*0.62)))
b=cut(0,0,900,280,BG,Y,32)
b+="".join(f'<path d="M{x} 280L{x+110} 0" stroke="{C}" opacity=".08" stroke-width="3"/>' for x in range(380,900,34))
b+=f'<rect width="900" height="34" fill="{Y}"/>'+t(24,23,"SYSTEM ONLINE // ACCESS GRANTED",14,BG)
b+=t(44,150,NAME,size,C,'transform="translate(-4,0)"')+t(44,150,NAME,size,R,'transform="translate(4,0)" opacity=".8"')+t(44,150,NAME,size,W)
b+=f'<g class="g">{t(44,150,NAME,size,Y)}</g>'+f'<clipPath id="c"><rect x="44" y="172" height="32" width="600"><animate attributeName="width" values="0;600;600;0" keyTimes="0;0.5;0.9;1" dur="6s" repeatCount="indefinite"/></rect></clipPath><g clip-path="url(#c)">{t(46,195,ROLE,18,Y)}</g>'
b+=t(46,245,f"> LOCATION: {CITY}",14,C)+f'<rect class="b" x="330" y="232" width="10" height="16" fill="{C}"/>'
b+=f'<rect class="s" y="0" width="900" height="3" fill="{C}" opacity=".25"/>'
save("hero",280,b)

for n,label,col in [("linkedin","LINKEDIN",C),("github","GITHUB",Y),("email","EMAIL",R)]:
    save(n,60,cut(1,1,258,58,P,col)+f'<rect x="1" y="1" width="12" height="43" fill="{col}"/>'+t(30,23,"OPEN CHANNEL",10,col)+t(30,46,label,22)+t(222,39,">>",20,col),260)

b=cut(0,0,900,230,BG,C)+title("ABILITIES")
for i,(k,n,a,d) in enumerate(ABILITIES):
    x=20+i*218
    b+=cut(x,64,206,146,P,"#333345")+f'<g class="p" style="animation-delay:{i*0.4}s">'+cut(x+14,78,40,40,Y,k=9)+'</g>'+t(x+27,105,k,20,BG)+t(x+14,145,n,20,C)+t(x+14,171,a,13)+t(x+14,192,d,12,"#9a9aaa")
save("abilities",230,b)

for n,label in [("core","CORE TECH STACK"),("other","OTHER TECH STACK"),("tools","SECURITY TOOLS")]:
    save(n,64,cut(0,0,900,64,BG,Y)+title(label)+f'<rect class="b" x="860" y="24" width="14" height="18" fill="{R}"/>')

h=70+len(QUESTS)*42
b=cut(0,0,900,h,BG,R)+title("QUEST LOG")
for i,(st,q) in enumerate(QUESTS):
    y=64+i*42
    col=Y if st=="ACTIVE" else "#77778a"
    b+=cut(20,y,860,34,P,k=10)+t(34,y+22,f"[{st}]",13,col)+t(130,y+22,q,14)
save("quests",h,b)

save("contrib",64,cut(0,0,900,64,BG,Y)+title("CONTRIBUTIONS"))

save("footer",90,cut(0,0,900,90,Y,k=24)+t(450,45,"STAY SECURE, CHOOMBA",28,BG,'text-anchor="middle"')+t(450,70,"HACK ETHICALLY // ONLY WITH PERMISSION",12,BG,'text-anchor="middle"'))
