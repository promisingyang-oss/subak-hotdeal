import subprocess
from PIL import Image
import io
urls = {
 # gmarket
 "gm-221697646":"https://gdimg.gmarket.co.kr/221697646/still/1000",
 "gm-4879733773":"https://gdimg.gmarket.co.kr/4879733773/still/1000",
 "gm-3291898652":"https://gdimg.gmarket.co.kr/3291898652/still/1000",
 "gm-4890624616":"https://gdimg.gmarket.co.kr/4890624616/still/1000",
 "gm-3305007640":"https://gdimg.gmarket.co.kr/3305007640/still/1000",
 "gm-4358859272":"https://gdimg.gmarket.co.kr/4358859272/still/1000",
 "gm-4868625835":"https://gdimg.gmarket.co.kr/4868625835/still/1000",
 "gm-2369017784":"https://gdimg.gmarket.co.kr/2369017784/still/1000",
}
for k,u in urls.items():
    b=subprocess.run(["curl","-sSL","-m","30","-A","Mozilla/5.0","-o","-",u],capture_output=True).stdout
    try:
        im=Image.open(io.BytesIO(b)); print(k,"OK",im.size,len(b))
    except Exception as e:
        print(k,"FAIL",len(b),str(e)[:60])
