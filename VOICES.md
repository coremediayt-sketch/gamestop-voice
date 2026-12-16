# Saved voice setups (tested 2026-12-16, CPU only, no weights committed)

## 1. Kokoro Nicola (preferred daily voice)
- Model: Kokoro-82M, voice `im_nicola` (Italian male), via kokoro-onnx
- Licence: model Apache-2.0 (huggingface.co/hexgrad/Kokoro-82M), kokoro-onnx MIT. Commercial/monetised YouTube use allowed. No watermark.
- Install: `pip install kokoro-onnx soundfile` ; download kokoro-v1.0.onnx + voices-v1.0.bin from kokoro-onnx GitHub releases (do not commit weights)
- Generate: `Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin').create(text, voice='im_nicola', speed=1.0, lang='it')` ; write numbers out in Italian; chunk by paragraph; join in pauses; loudnorm -16 LUFS
- Runtime: 22.68s audio in 5.0s CPU; ~1.5 min per 6-min video; install ~524MB, RAM 0.9GB
- Pronunciation: cleanest of tested models; known flag: 'area' heard as "l'aria" by Whisper; BCE may need 'bi ci e' spelling

## 2. Chatterbox Multilingual (alternative)
- Model: ResembleAI Chatterbox Multilingual, language_id='it', built-in default voice (no Italian male default)
- Licence: MIT (huggingface.co/ResembleAI/chatterbox). Commercial use allowed. NOTE: embeds inaudible Perth watermark in generated audio.
- Install: `pip install chatterbox-tts` (pulls torch, ~5.9GB + 3.0GB weights, RAM 7.2GB; do not commit weights)
- Generate: `ChatterboxMultilingualTTS.from_pretrained(device='cpu').generate(text, language_id='it')` ; chunk by sentence/paragraph; loudnorm -16 LUFS
- Runtime: 23.90s audio in 97.1s CPU; ~25 min per 6-min video
- Pronunciation: more errors than Kokoro (e.g. scommettono, Reddit phrase); phonetic fixes + Whisper check required

## Test script used for both
Oggi compie gli anni una storia che ha cambiato i soldi: il ventotto gennaio duemilaventuno, GameStop passa da diciassette dollari a quasi cinquecento. I fondi esagerano, scommettono contro il centoquaranta per cento delle azioni, poi Reddit se ne accorge. E l'euro? Nasce nel millenovecentonovantanove, con Maastricht, la BCE e mille novecentotrentasei virgola ventisette lire per un euro.

## Also tested, not saved as daily setup
- Qwen3-TTS 1.7B CustomVoice Aiden: Apache-2.0, ~33 min CPU per 6-min video, no Italian speaker.
- VoxCPM2: Apache-2.0 but requires CUDA >=12 / ~8GB VRAM; not feasible free CPU.
- Avoid XTTS/F5: non-commercial licences.
