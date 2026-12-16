# Chatterbox Multilingual Italian. Licence MIT. NOTE: Perth inaudible watermark embedded.
# pip install chatterbox-tts torchaudio ; weights download from HF ResembleAI/chatterbox. Do not commit weights.
import sys, torchaudio
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
text=open(sys.argv[1]).read() if len(sys.argv)>1 else 'Oggi compie gli anni una storia che ha cambiato i soldi.'
m=ChatterboxMultilingualTTS.from_pretrained(device='cpu')
wav=m.generate(text,language_id='it')
torchaudio.save('out.wav',wav,m.sr)
print('wrote out.wav',m.sr)
