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
CHUNKS={
'euro-long5.mp3':"Torniamo ai fatti. La Grecia adotta l'èuro nel duemilauno, un anno prima dell'arrivo delle banconote. Così, il primo gennaio del duemiladue, banconote e monete in èuro entrano in circolazione in dodici paesi, con una popolazione complessiva di circa trecentootto milioni di persone, secondo la Banca Centrale Europea. Da quel momento le monete nazionali vengono sostituite e poi ritirate. L'area dell'èuro non resta ferma: secondo la Commissione europea, entrano la Slovenia nel duemilasette, Cipro e Malta nel duemilaotto, la Slovacchia nel duemilanove, l'Estonia nel duemilaundici, la Lettonia nel duemilaquattordici, la Lituania nel duemilaquindici, la Croazia nel duemilaventitré e la Bulgaria nel duemilaventisei. Ogni ingresso richiede il rispetto dei criteri di convergenza.",
'euro-long6.mp3':"Che cosa fa, in concreto, la Banca Centrale Europea? Fatto: la bi ci è stabilisce i tassi di interesse di riferimento per l'area dell'èuro, con l'obiettivo primario della stabilità dei prezzi. Questi tassi influenzano il costo del denaro per banche, imprese e famiglie. Questo è un esempio semplificato, non una promessa su ogni singolo prestito: se i tassi di riferimento salgono, prendere denaro a prestito tende a costare di più; se scendono, tende a costare di meno. La politica monetaria è quindi comune, mentre le decisioni sui bilanci pubblici restano principalmente dei singoli governi nazionali, dentro regole europee comuni. Questa distinzione è un fatto istituzionale: una sola moneta e una sola politica monetaria, ma più bilanci nazionali.",
'euro-long7.mp3':"Vediamo le conseguenze quotidiane, separando fatti e interpretazione. Fatti, secondo la Commissione europea: tra i paesi partecipanti non si pagano più costi di cambio tra monete nazionali, i prezzi sono espressi nella stessa moneta e quindi più facili da confrontare, e viaggiare o commerciare dentro l'area richiede una sola moneta. Interpretazione: gli stessi vantaggi hanno un rovescio. Se l'economia di un paese rallenta mentre quella di un altro cresce, un unico tasso di interesse può non essere la risposta ideale per entrambi. Inoltre, un governo non può più usare la svalutazione di una moneta nazionale per rendere le proprie esportazioni meno care all'estero, perché quella moneta non esiste più. Quanto questi limiti pesino rispetto ai vantaggi è materia di dibattito, e le risposte cambiano a seconda del paese e del periodo. Per questo, in questa storia, i fatti vanno tenuti separati dalle opinioni."
}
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
