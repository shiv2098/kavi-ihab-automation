# Production setup and status

## Narration
Kokoro is not installed in the current runtime. The ZIP includes a local TTS script and a Colab quickstart notebook. The model card lists Apache-2.0 weights; preserve notices and independently verify the chosen voice pack's licence and provenance before monetized use. Candidate voice: am_michael; audition before approval.

## Captions
The included estimated SRT is only a pace-based draft. After narration is available, run local Whisper:
```bash
pip install -U openai-whisper
whisper audio/narration.wav --model base --language English --task transcribe --output_format srt --output_dir captions
```
Proofread against the audio and save captions_final.srt.

## Final render
FFmpeg is available. After narration and final SRT are present, run the included render_final_with_ffmpeg.sh script.

The current visual-only preview is 53.0 seconds, 1080×1920, 24 fps, with original procedural fizz ambience. It has no narration or final captions.

## Review and publishing
Keep the upload Private until explicit approval. No upload, schedule or publication action has been taken.
