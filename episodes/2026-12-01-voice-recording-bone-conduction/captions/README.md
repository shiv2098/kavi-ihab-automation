# Caption status

captions_estimated.srt is a provisional word-rate timing draft at 150 WPM, not aligned to recorded narration.

After generating audio/narration.wav, use local Whisper (MIT code licence):
```bash
pip install -U openai-whisper
whisper audio/narration.wav --model base --language English --task transcribe --output_format srt --output_dir captions
```
Proofread and save as captions/captions_final.srt.
