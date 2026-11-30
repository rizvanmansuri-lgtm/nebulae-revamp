#!/usr/bin/env python3
"""Menu icons from the team's icon set (assets/images/menu/*.webp): column-title icons + protocol logos on Products-menu cards.
Edits index.html (source of truth); then run apply_index_header.py. Idempotent."""
import re,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COL={'Smart Metering':'smart-metering','Smart Infrastructure':'smart-infrastructure','Energy Management':'energy-management',
 'Development':'development','RF - Survey':'rf-survey','Cloud':'cloud','IOT Dashboard':'iot-dashboard',
 'Smart City':'smart-city','Agriculture & Energy':'agriculture-energy','Industrial & Automotive':'industrial-automotive','Healthcare':'health-care','Defence':'defence'}
PROTO={'LoRa':'lora','Wi-SUN':'wi-sun','Zigbee':'zigbee','Wi-Fi':'wifi','LTE':'lte'}
def img(n,alt,sz): return f'<img src="assets/images/menu/{n}.webp" alt="{alt}" width="{sz}" height="{sz}" decoding="async">'
p=ROOT+'/index.html'; s=open(p,encoding='utf-8').read(); n1=n2=0
def col(m):
    global n1
    t=m.group(3).replace('&amp;','&').strip()
    if t not in COL: return m.group(0)
    n1+=1; return f'{m.group(1)}{img(COL[t],"",28)}{m.group(2)}'
s=re.sub(r'(<div class="atl-mega__col-icon[^"]*"[^>]*>)(?:<svg.*?</svg>|<img[^>]*>)(\s*</div>\s*<div>\s*<p class="atl-mega__col-title">([^<]*)</p>)',lambda m:col(m),s,flags=re.S)
# the regex above groups differ; simple second pass for clarity
def card(m):
    global n2
    nm=re.sub(r'^RS485 To ','',m.group(3).strip())
    if nm not in PROTO: return m.group(0)
    n2+=1; return f'{m.group(1)}{img(PROTO[nm],nm,28)}{m.group(2)}'
s=re.sub(r'(<(?:a|span) [^>]*class="atl-prod-card[^"]*"[^>]*>\s*<span class="atl-prod-card__icon">)(?:<svg.*?</svg>|<img[^>]*>)(</span>\s*<span class="atl-prod-card__name">([^<]*))',lambda m:card(m),s,flags=re.S)
open(p,'w',encoding='utf-8').write(s); print('menu column icons',n1,'| protocol logos',n2)
