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
'euro-short.mp3':OPEN+" I fatti, in breve: quel giorno l'èuro è introdotto come moneta elettronica e contabile in undici paesi, Italia compresa. Banconote e monete nazionali restano in circolazione; quelle in èuro arrivano il primo gennaio del duemiladue. Per l'Italia il tasso di conversione è fissato a mille novecento trentasei virgola ventisette lire per un èuro. Secondo la Commissione europea, la moneta unica elimina i costi di cambio tra i paesi partecipanti e rende i prezzi più facili da confrontare. Ma la politica monetaria diventa una sola per economie diverse. Come si è arrivati a questa scelta, e quali compromessi comporta? Continua nel video completo.",
'euro-long1.mp3':OPEN+" I fatti, in breve: quel giorno l'èuro è introdotto come moneta elettronica e contabile in undici paesi, Italia compresa. Banconote e monete nazionali restano in circolazione; quelle in èuro arrivano il primo gennaio del duemiladue. I tassi di conversione delle monete nazionali sono fissati in modo irrevocabile. Per l'Italia, un èuro vale mille novecento trentasei virgola ventisette lire. Questo significa che, dal millenovecentonovantanove, l'èuro esiste nei conti e nei pagamenti elettronici, anche se nelle tasche restano ancora lire, franchi e marchi. Per capire perché i paesi partecipanti hanno scelto una moneta comune, bisogna partire dalla situazione precedente.",
'euro-long2.mp3':"Prima dell'èuro, ogni paese partecipante aveva la propria moneta nazionale. Questo è un esempio, non un fatto storico specifico: un viaggiatore che attraversava più paesi doveva cambiare denaro, e il cambio poteva comportare costi e commissioni. Un'impresa che vendeva in un altro paese riceveva pagamenti in una moneta diversa, il cui valore poteva cambiare prima dell'incasso. Secondo la Commissione europea, tra gli obiettivi e i benefici attesi della moneta unica ci sono l'eliminazione dei costi di cambio tra i paesi partecipanti, prezzi più trasparenti e più facili da confrontare, e pagamenti più semplici. Nel millenovecentonovantuno, a Màstricht, gli Stati membri concordano il percorso verso la moneta unica. Le regole di ingresso sono chiamate criteri di convergenza.",
'euro-long3.mp3':"I criteri di convergenza, secondo la Commissione europea, riguardano quattro aree: stabilità dei prezzi, finanze pubbliche sostenibili, stabilità del tasso di cambio e tassi di interesse a lungo termine contenuti. Per le finanze pubbliche, i valori di riferimento sono un deficit non superiore al tre per cento del prodotto interno lordo e un debito non superiore al sessanta per cento, oppure in diminuzione sufficiente verso quel valore. La Banca Centrale Europea, la bi ci è, conduce la politica monetaria per l'area dell'èuro. Il suo obiettivo primario, stabilito dai trattati, è mantenere la stabilità dei prezzi. Il primo gennaio del duemiladue entrano in circolazione banconote e monete in èuro, e le monete nazionali vengono poi ritirate.",
'euro-long4.mp3':"Ora separiamo i fatti dall'interpretazione. Fatti: oggi l'èuro è usato in ventuno paesi da circa trecentocinquantasei milioni di persone, secondo la Commissione europea. Tra i paesi partecipanti non ci sono più costi di cambio tra monete nazionali, perché la moneta è la stessa. La politica monetaria è unica per tutta l'area. Interpretazione: il compromesso è che un unico tasso di interesse può risultare più adatto ad alcuni paesi e meno ad altri, quando le loro economie si muovono in modo diverso. Inoltre, un singolo paese non può più svalutare una propria moneta nazionale, perché quella moneta non esiste più. Quanto pesino vantaggi e limiti è oggetto di dibattito economico e politico. I fatti di partenza, però, restano questi: l'èuro nasce il primo gennaio del millenovecentonovantanove, e arriva nelle tasche il primo gennaio del duemiladue."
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
