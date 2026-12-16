# Kokoro-82M im_nicola (Italian male). Model Apache-2.0, kokoro-onnx MIT.
# pip install kokoro-onnx soundfile ; download kokoro-v1.0.onnx + voices-v1.0.bin
# from kokoro-onnx GitHub releases. Do not commit weights.
import sys, soundfile as sf
from kokoro_onnx import Kokoro
text=open(sys.argv[1]).read() if len(sys.argv)>1 else 'Oggi compie gli anni una storia che ha cambiato i soldi.'
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
samples,rate=k.create(text,voice='im_nicola',speed=1.0,lang='it')
sf.write('out.wav',samples,rate)
print('wrote out.wav',rate)
