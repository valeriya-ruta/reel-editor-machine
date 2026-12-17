from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/tmp/r1217/FiraSansExtraCondensed-'
RED=(214,24,32)
def fit(d,t,font,w):
    return d.textlength(t,font=font)
def title(img, lines, cap, out):
    im=Image.open(img).convert('RGB'); d=ImageDraw.Draw(im)
    y=230
    for txt,style,size in lines:
        f=ImageFont.truetype(F+style+'.ttf',size)
        w=d.textlength(txt,font=f); x=(1080-w)/2
        sh=Image.new('L',im.size,0); ImageDraw.Draw(sh).text((x,y),txt,font=f,fill=160)
        im.paste((0,0,0),mask=sh.filter(ImageFilter.GaussianBlur(10)))
        d.text((x,y),txt,font=f,fill=RED if style.endswith('Red') or txt==lines[0][0] else 'white')
        y+=int(size*0.86)
    f=ImageFont.truetype(F+'Black.ttf',66); yy=1330
    for c in cap:
        w=d.textlength(c,font=f); d.text((1080-90-w,yy),c,font=f,fill='white',stroke_width=3,stroke_fill=(0,0,0)); yy+=62
    im.resize((540,960)).save(out)
title('h1.png',[('Сайт,','Black',190),('що врятує','Black',150),('СММ для бьюті','BlackItalic',140)],['цей сайт','змінить','твоє життя'],'m1.png')
title('h2.png',[('Кращий','Black',200),('друг','Black',170),('СММ','BlackItalic',220)],['цей сайт','зробить','з тебе'],'m2.png')
title('h3.png',[('Хочеш','Black',190),('набрати підписників','Black',112),('в 2027?','BlackItalic',190)],['стати','відомою','у 2027'],'m3.png')
