import json,urllib.request,http.cookiejar,time,base64
cj=http.cookiejar.MozillaCookieJar('cookies.txt');cj.load(ignore_discard=True,ignore_expires=True)
op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
H={'User-Agent':'Mozilla/5.0','Referer':'https://speechma.com/voice/ruggero-italian','Origin':'https://speechma.com','Content-Type':'application/json'}
def post(u,p):
    req=urllib.request.Request(u,data=json.dumps(p).encode(),headers=H)
    return op.open(req,timeout=180).read()
text="GameStop era quasi morta: negozi di videogiochi, la gente compra online, azione a 17 dollari. I grandi fondi ci scommettono contro: è come vendere una cosa che non hai, sperando di ricomprarla a meno. Solo che esagerano: scommettono contro più azioni di quelle che esistono. Il 140%. A quel punto su Reddit uno se ne accorge e scrive: ragazzi, qui c'è una trappola. E migliaia di persone iniziano a comprare. L'azione sale… e i fondi, per non perdere tutto, sono costretti a ricomprare anche loro. Ma se comprano tutti insieme, il prezzo esplode. Da 17 dollari a quasi 500 in pochi giorni. E qui succede la cosa più assurda di tutte: l'app che usavano per comprare… spegne il pulsante 'compra'. Perché? Continua nel video completo."
cp=json.load(open('pass.json'))['pass']
for ep in ['studio-tts.php','tts-api.php']:
    payload={'text':text,'voice':'ai-it-it-audiobook-m','pitch':0,'rate':0,'style':'Audiobook','captcha_pass':cp}
    try:
        r=post('https://speechma.com/com.api/'+ep,payload)
    except Exception as e:
        print(ep,'ERR',e);continue
    print(ep,r[:1500].decode('utf-8','ignore'))
    open('resp-'+ep+'.json','wb').write(r)
    if b'error' not in r[:200].lower():
        break
