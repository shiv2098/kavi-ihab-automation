"""Optional local Kokoro test. Check selected voice-pack commercial terms first."""
from kokoro import KPipeline
import soundfile as sf
import numpy as np

SCRIPT = """Why does a striped skunk stomp its front feet when threatened? It isn't a tantrum. It's part of a warning display. During 2,668 hours of field tracking, researchers recorded 207 defensive postures. A raised tail was the most common signal, appearing in 69 percent; stomping appeared in 17 percent. Here's the clue: stomps occurred more often in tall vegetation, where visual warning displays were limited. That suggests the stomp adds another channel when the skunk's black-and-white pattern is harder to see. It may be sound or ground vibration—but the study did not test which. The spray itself is a chemical defence containing volatile sulfur compounds called thiols. And the skunk doesn't always spray: 42.5 percent of encounters ended with it running away. The stomp is part of an escalating warning system, not a guaranteed countdown to a blast."""

pipeline = KPipeline(lang_code="a")
chunks = []
for _, _, audio in pipeline(SCRIPT, voice="am_michael", speed=0.94, split_pattern=r"\n+"):
    chunks.append(audio)
if not chunks:
    raise RuntimeError("Kokoro returned no audio chunks")
wave = np.concatenate(chunks)
sf.write("narration.wav", wave, 24000)
print("Wrote narration.wav. Verify voice-pack rights before commercial use.")
