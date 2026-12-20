import json, io, sys, time
from curl_cffi import requests as cr
from PIL import Image
W="/workspace/subak-hotdeal/work/20261220-1100"
oh=json.load(open(W+'/verify_ohou.json',encoding='utf-8'))
v29=json.load(open(W+'/verify29.json',encoding='utf-8'))
sel_ohou=['3657601','3373453','3097405','2297643','3312943','2110722','3798815','2132171','3645110','3559531','3831694','1700346','3672269','3529649','3485007','3672919','3559522','3490248','3795108','3302193','3618992','3827559','2180249','3535471','2844684','3475974','4304470','4137145','4331901','4226936']
sel29=['4236191','4327895','4144972','4309995','4261167','3880805','4260291','4307980','4372182']
selgm=['2101090110','2722549520']
urls={}
for g in sel_ohou: urls['ohou_'+g]=oh[g].get('ogimg')
for p in sel29: urls['29_'+p]=v29[p].get('image')
for c in selgm: urls['gm_'+c]=f'https://gdimg.gmarket.co.kr/{c}/still/1000'
s=cr.Session(impersonate='chrome124')
out={}
for k,u in urls.items():
    try:
        r=s.get(u,timeout=40,headers={'User-Agent':'Mozilla/5.0'})
        try:
            im=Image.open(io.BytesIO(r.content)); w,h=im.size
        except Exception as e: w=h=None
        out[k]={'url':u,'status':r.status_code,'w':w,'h':h,'len':len(r.content),'ctype':r.headers.get('content-type')}
        print(k,r.status_code,w,h,len(r.content),'OK' if r.status_code==200 and w and min(w,h)>=640 else 'BAD', u[:110],flush=True)
    except Exception as e:
        out[k]={'url':u,'error':str(e)}; print(k,'ERR',e,flush=True)
json.dump(out,open(W+'/imgcheck.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
