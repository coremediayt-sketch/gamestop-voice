import json,urllib.request,urllib.error,http.cookiejar,time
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
text="GameStop era quasi morta: negozi di videogiochi, la gente compra online, azione a 17 dollari. I grandi fondi ci scommettono contro: è come vendere una cosa che non hai, sperando di ricomprarla a meno. Solo che esàgerano: scommettono contro più azioni di quelle che esistono. Il centoquaranta per cento. A quel punto su Reddit uno se ne accorge e scrive: ragazzi, qui c'è una trappola. E migliaia di persone iniziano a comprare. L'azione sale… e i fondi, per non perdere tutto, sono costretti a ricomprare anche loro. Ma se comprano tutti insieme, il prezzo esplode. Da 17 dollari a quasi 500 in pochi giorni. E qui succede la cosa più assurda di tutte: l'app che usavano per comprare… spegne il pulsante 'compra'. Perché? Continua nel video completo."
cp=json.load(open('pass.json'))['pass']
st,ct,r=post({'text':text,'voice':'ai-it-it-audiobook-m','captcha_pass':cp})
print(st,ct,r[:800])
for i in range(120):
    if 'json' not in ct:
        open('voice-v3.mp3','wb').write(r);print('AUDIO',len(r));break
    d=json.loads(r);print('JSON',d)
    if d.get('file'):
        st,ct,r=post({'action':'file','file':d['file']});print(st,ct,len(r));continue
    if d.get('job_token'):
        time.sleep(3);st,ct,r=post({'action':'poll','job_token':d['job_token']});print(st,ct,r[:500]);continue
    break
