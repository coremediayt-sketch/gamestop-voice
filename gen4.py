import json,urllib.request,urllib.error,http.cookiejar,time,os
cj=http.cookiejar.MozillaCookieJar('cookies.txt');cj.load(ignore_discard=True,ignore_expires=True)
op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
H={'User-Agent':'Mozilla/5.0','Referer':'https://speechma.com/voice/ruggero-italian','Origin':'https://speechma.com','Content-Type':'application/json'}
EP='https://speechma.com/com.api/studio-tts.php'
def post(p):
    req=urllib.request.Request(EP,data=json.dumps(p).encode(),headers=H)
    try:
        r=op.open(req,timeout=180);return r.status,r.headers.get('Content-Type',''),r.read()
    except urllib.error.HTTPError as e:
        return e.code,e.headers.get('Content-Type',''),e.read()
CHUNKS={'euro-ch7.mp3':"Chiudiamo con l'èuro di oggi, in numeri. Secondo la Commissione europea, l'èuro è usato in ventuno paesi da circa trecentocinquantasei milioni di persone. Ricapitoliamo la linea del tempo. Primo gennaio millenovecentonovantanove: l'èuro viene introdotto come moneta elettronica e contabile in undici paesi, Italia compresa, mentre banconote e monete nazionali restano in circolazione. Primo gennaio duemiladue: entrano in circolazione banconote e monete in èuro. Negli anni successivi altri paesi adottano l'èuro, fino ai ventuno di oggi. Se dovete ricordare una sola cosa, è questa: l'èuro è nato prima nei conti e nei pagamenti elettronici, e solo tre anni dopo è arrivato nelle tasche come contante. Due date, una sola moneta: millenovecentonovantanove e duemiladue."}
cp=json.load(open('pass.json'))['pass']
for name,text in CHUNKS.items():
    if os.path.exists(name) and os.path.getsize(name)>10000:
        print(name,'SKIP');continue
    st,ct,r=post({'text':text,'voice':'ai-it-it-audiobook-m','captcha_pass':cp})
    print(name,st,ct,r[:300])
    for i in range(120):
        if 'json' not in ct:
            open(name,'wb').write(r);print(name,'AUDIO',len(r));break
        d=json.loads(r);print(name,'JSON',d)
        if d.get('file'):
            st,ct,r=post({'action':'file','file':d['file']});continue
        if d.get('job_token'):
            time.sleep(3);st,ct,r=post({'action':'poll','job_token':d['job_token']});continue
        break
