# Local narration — pending

Kokoro is not installed in the current runtime, so no narration WAV was generated.

- Model: https://huggingface.co/hexgrad/Kokoro-82M
- Model card lists Apache-2.0 for weights; preserve notices.
- Verify the exact selected voice pack's commercial permission and provenance separately. If unclear, do not use it for monetized content.
- Candidate voice: am_michael; audition for mature male English documentary delivery.
- Do not use ElevenLabs free output or paid-credit generation.

Local setup (Python 3.10/3.11 recommended):
```bash
pip install 'kokoro>=0.9.4' soundfile numpy
sudo apt-get install espeak-ng
python audio/generate_kokoro.py
```
Use only genuinely free local compute. Stop if asked for billing, upgrade or paid compute.
