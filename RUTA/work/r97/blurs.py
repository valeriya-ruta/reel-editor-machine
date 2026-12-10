def multi(boxes, s=20):
    def f(sub):
        parts, last = [], None
        for i, (x, y, w, h) in enumerate(boxes):
            src = "" if last is None else "[%s]" % last
            parts.append("%ssplit[a%d][b%d];[b%d]crop=%d:%d:%d:%d,gblur=sigma=%d,format=yuv420p[c%d];[a%d][c%d]overlay=%d:%d%s"
                         % (src, i, i, i, w, h, x, y, s, i, i, i, x, y, ("[o%d]" % i) if i < len(boxes) - 1 else ""))
            last = "o%d" % i
        return ",".join(parts[:1]) + (";" + ";".join(parts[1:]) if len(parts) > 1 else "")
    return f
BLURS = {
 "crm1": multi([(60, 880, 460, 380), (0, 460, 1080, 150)]),
 "crm2": multi([(100, 330, 760, 1130), (0, 240, 1080, 380)]),
 "crm3": multi([(260, 620, 420, 640), (0, 150, 1080, 200)]),
 "crm4": multi([(140, 360, 880, 840), (0, 150, 1080, 320)]),
 "quo":  multi([(0, 380, 1080, 480)]),
 "call": multi([(0, 350, 1080, 400)]),
}
