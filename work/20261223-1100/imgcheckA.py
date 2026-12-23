import json, io
from curl_cffi import requests as cr
from PIL import Image
W="/workspace/subak-hotdeal/work/20261223-1100"
oh=json.load(open(W+'/verifyA_ohou.json',encoding='utf-8'))
v29=json.load(open(W+'/verifyA_29.json',encoding='utf-8'))
sel_ohou='2434133 2434076 2434134 3959583 4377937 2452836 4279291 3452712 2107899 4302466 4316997 383220 3835833 4242878 4333405 3817612 3791240 3966995 3437050 3802234 753945 3781290 2431516 3182153 3787963 3394202 3167471 923545 4345813 4137122 2389913'.split()
sel29='4307964 3865187 4229535 4342917 4410198'.split()
OVERRIDE={
 'ohou_2434076':'https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/productions/images/169932465449446362.jpg?w=1200',
 'ohou_2107899':'https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/productions/images/168558633260655267.jpg?w=1200',
}
urls={}
for g in sel_ohou: urls['ohou_'+g]=OVERRIDE.get('ohou_'+g) or oh[g].get('ogimg')
for p in sel29: urls['29_'+p]=v29[p].get('image') or v29[p].get('ogimg')
s=cr.Session(impersonate='chrome124')
out={}
for k,u in urls.items():
    r=s.get(u,timeout=40,headers={'User-Agent':'Mozilla/5.0'})
    try:
        im=Image.open(io.BytesIO(r.content)); w,h=im.size
    except Exception: w=h=None
    ok = r.status_code==200 and w and min(w,h)>=640
    out[k]={'url':u,'status':r.status_code,'w':w,'h':h,'len':len(r.content),'ok':ok,'override':k in OVERRIDE}
    print(k,r.status_code,w,h,'OK' if ok else 'BAD')
json.dump(out,open(W+'/imgcheckA.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('total',len(out),'bad:',[k for k,v in out.items() if not v.get('ok')])
