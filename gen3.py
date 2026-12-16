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
CHUNKS={'euro-outro.mp3':"Se questo video ti è piaciuto, lascia un làik e iscriviti al canale. Grazie mille per aver guardato: ci vediamo domani, con un nuovo anniversario."}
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
