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
OPEN="Oggi compie gli anni una storia che ha cambiato i soldi: primo gennaio millenovecentonovantanove, nasce l'èuro."
CHUNKS={
'euro-short.mp3':OPEN+" Ma attenzione: quel giorno, in tasca, non cambiò niente. L'èuro nasce come moneta elettronica e contabile in undici paesi, Italia compresa. Lire, franchi e marchi restano nelle tasche, ma in banca conti e pagamenti cominciano a convertirsi. Per l'Italia il cambio è fissato: un èuro vale mille novecento trentasei virgola ventisette lire. Perché farlo? Per viaggiare, comprare e vendere senza cambiare moneta a ogni confine. Solo che mettere insieme paesi diversi, con una sola banca centrale, è una scommessa enorme. E quando arrivano le banconote, tre anni dopo, comincia la parte più difficile. Continua nel video completo.",
'euro-long1.mp3':OPEN+" Ma attenzione: quel giorno, in tasca, non cambiò niente. L'èuro nasce come moneta elettronica e contabile in undici paesi, Italia compresa. Lire, franchi e marchi restano nelle tasche. In banca, però, conti, prezzi e pagamenti cominciano a convertirsi, con cambi fissati per sempre. Per l'Italia, un èuro vale mille novecento trentasei virgola ventisette lire. Le banconote e le monete arrivano solo il primo gennaio del duemiladue. Quindi l'èuro ha due compleanni: quello invisibile del millenovecentonovantanove, e quello che tutti ricordano, con le monete in mano, del duemiladue. Per capire perché è nato, dobbiamo tornare a quando in Europa ogni paese aveva la sua moneta.",
'euro-long2.mp3':"Immagina una vacanza in macchina: Italia, Francia e Germania. A ogni confine cambi i soldi, paghi una commissione e ti restano in tasca monete straniere. Per un'azienda è peggio: vende oggi, viene pagata tra mesi, e nel frattempo il cambio può muoversi e mangiarsi il guadagno. Confrontare i prezzi tra paesi è un continuo calcolo mentale. L'idea della moneta unica nasce per togliere questi attriti: un solo mercato, una sola moneta. Ma non basta stamparla. Se ogni paese continua a spendere e a indebitarsi come vuole, la moneta comune si indebolisce per tutti. Per questo, nel millenovecentonovantuno, a Màstricht, i paesi europei decidono le regole di ingresso: le chiamano criteri di convergenza.",
'euro-long3.mp3':"In parole semplici, per entrare nell'èuro un paese deve dimostrare di avere i conti in ordine: inflazione bassa e stabile, finanze pubbliche sotto controllo, cambio stabile e tassi di interesse vicini a quelli degli altri. Come riferimento, il deficit pubblico non deve superare il tre per cento del prodotto interno lordo, e il debito pubblico deve stare intorno al sessanta per cento, o almeno scendere in modo convincente. È un esame difficile, e molti paesi devono tagliare spese e rimettere ordine ai bilanci. Intanto nasce la Banca Centrale Europea, la bi ci è: decide la politica monetaria per tutta l'area dell'èuro, con l'obiettivo principale di tenere i prezzi stabili. Il primo gennaio del duemiladue, infine, banconote e monete entrano nelle tasche di milioni di persone: è il momento in cui l'èuro diventa reale per tutti.",
'euro-long4.mp3':"Che cosa è cambiato da allora? I vantaggi si vedono ogni giorno: niente costi di cambio quando viaggi o compri in un altro paese dell'èuro, prezzi più facili da confrontare, e imprese che vendono oltre confine senza il rischio del cambio. Ma c'è anche il rovescio. La politica monetaria è una sola per economie diverse: il tasso di interesse deciso dalla bi ci è può andare bene per un paese in crescita ed essere troppo alto, o troppo basso, per un altro in difficoltà. E un paese non può più svalutare la propria moneta per rendere le sue merci più economiche: quando arriva una crisi, l'aggiustamento passa da bilanci, salari e prezzi, e questo può creare tensioni forti. Oggi l'èuro è usato in ventuno paesi da circa trecentocinquantasei milioni di persone. È nato invisibile, in un computer, il primo gennaio del millenovecentonovantanove. E da allora, ogni volta che paghi un caffè, stai usando quella scommessa."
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
