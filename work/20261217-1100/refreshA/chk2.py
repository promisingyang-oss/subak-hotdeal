import subprocess,io,json
from PIL import Image
P="https://prs.ohousecdn.com/apne2/any/uploads/productions/"
O="https://image.ohousecdn.com/i/bucketplace-v2-development/uploads/"
C="https://img.29cm.co.kr/item/"
urls={
"4231939":P+"v1-545189552324608.jpg?w=1200",
"4005486":P+"v1-482181540151360.jpg?w=1200",
"4242632":O+"openapi/17086630/1790666427684.jpg?w=1200",
"4229318":O+"openapi/17086630/1789603311128.jpg?w=1200",
"4239717":O+"openapi/17086630/1790550999242.jpg?w=1200",
"3794148":O+"openapi/22669232/1761226840532.jpg?w=1200",
"3071391":O+"openapi/20605042/1726129140007.jpg?w=1200",
"3870286":O+"openapi/11297412/1770710316545.jpg?w=1200",
"4137025":P+"v1-517207783493760.jpg?w=1200",
"3203388":P+"v1-309888109547584.jpg?w=1200",
"2290739":O+"productions/169318959965429265.jpg?w=1200",
"3342794":O+"openapi/11017181/1737701178124.jpg?w=1200",
"3150097":O+"openapi/12654307/1730189492634.jpg?w=1200",
"60689":O+"productions/167783034486226424.jpg?w=1200",
"3996827":P+"v1-439670162468992.jpg?w=1200",
"3033052":P+"v1-515071880806464.jpg?w=1200",
"3672610":P+"v1-402959544340608.jpg?w=1200",
"1596411":O+"productions/166380904845832537.jpg?w=1200",
"861832":P+"v1-539885717053504.jpg?w=1200",
"1598358":P+"v1-214681137954880.jpg?w=1200",
"3167474":P+"v1-343864088588352.jpg?w=1200",
"4233220":P+"v1-549110385205376.png?w=1200",
"3531189":P+"v1-373865402404928.jpg?w=1200",
"4172009":P+"v1-526836679397440.jpg?w=1200",
"4137124":P+"v1-538769864724608.jpg?w=1200",
"4171851":P+"v1-526828533305408.jpg?w=1200",
"4335092":C+"202610/11f1d107a8f1c8d5a0875fd08ff9c5d1.jpg",
"4251470":C+"202609/11f1b5768facc9f8a9b8cf1efc22d874.jpg",
"4335128":C+"202610/11f1d108628ae82183819ddd66ec2977.jpg",
"4236627":C+"202609/11f1b597c1cdb968a9b85f1434fe9425.jpg",
"4144954":C+"202608/11f1a05252275da28fdc07c51675b9f4.jpg",
"3615547":C+"202608/11f19aceaf71b05485e1c976ad46a094.jpg",
"4314264":C+"202610/11f1c9407d7e3959b393dd0c7d8837a3.jpg",
"4372514":C+"202611/11f1de65904833b997a8294154cf408d.jpg",
"4146628":C+"202608/11f19aca6270d9ac8fdc27056a6bf6dd.jpg",
"4225474":C+"202609/11f1ada183b960c0912729f4f1dc93bd.jpg",
"4271383":C+"202610/11f1d439b26f9f44b5d98f907c672c40.jpg",
}
bad=[]
for k,u in urls.items():
    b=subprocess.run(["curl","-sSL","-m","30","-A","Mozilla/5.0","-o","-",u],capture_output=True).stdout
    try:
        im=Image.open(io.BytesIO(b)); w,h=im.size
        if w<640 or h<640 or abs(w-h)>max(w,h)*0.05: bad.append((k,w,h)); print(k,"SMALL/NOTSQ",w,h)
    except Exception as e:
        bad.append((k,"fail",str(e)[:40])); print(k,"FAIL",len(b))
print("bad",bad)
