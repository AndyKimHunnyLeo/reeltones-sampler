# ReelTones • Fishing sampler

[Download the offline sampler](https://github.com/AndyKimHunnyLeo/reeltones-sampler/releases/latest/download/ReelTones-Sampler.html) and open it in a current desktop browser. Click **Reel loop** and vary the speed as you play. Click **Catch** to fade out the loop and play the reward cue.

This Web Audio example gives a fishing minigame three sounds with no dependencies. The download also includes an 8.65-second preview of the full fishing sequence.

For more control, [ReelTones Studio on itch.io](https://reeltones.itch.io/fishing-sfx-studio) (US$2) includes an offline editor and 120 WAVs. Adjust speed, tension, weight and seed, then export the result. The three free sounds below can be used on their own.

| File | Use it when |
| --- | --- |
| [Bobber](sounds/bobber-1.wav) | The float hits the water |
| [Reel](sounds/reel-loop-1.wav) | The player holds the retrieve button |
| [Catch](sounds/catch-1.wav) | The fish lands |

[![A hooked fish jumps over a mountain lake at sunset](lake.svg)](https://github.com/AndyKimHunnyLeo/reeltones-sampler/releases/latest)

[Listen to the sequence](https://github.com/AndyKimHunnyLeo/reeltones-sampler/releases/latest/download/ReelTones-Free.zip) by extracting the ZIP and opening `preview.wav`. The three individual sounds are included too.

## Put the loop in your game

Each WAV is 48 kHz, 16-bit mono PCM. Loop the **whole** reel clip, from sample 0 to 96,000 exclusive. In a browser, decode once and use a new AudioBufferSourceNode per cast. The sampler changes playback rate without restarting the loop. Pitch moves with speed.

```js
// Call after a user gesture with an active AudioContext and decoded reel buffer.
function retrieve(context, reel) {
  const source = context.createBufferSource()
  const level = context.createGain()
  source.buffer = reel
  source.loop = true
  source.connect(level).connect(context.destination)
  level.gain.value = 0.55
  source.start()
  return {
    speed(rate) {
      source.playbackRate.setTargetAtTime(rate, context.currentTime, 0.03)
    },
    land() {
      const now = context.currentTime
      level.gain.setTargetAtTime(0, now, 0.004)
      source.stop(now + 0.025)
    }
  }
}
```

For the complete example, see [index.html](index.html). To build the self-contained edition from this folder, run `python3 build.py` and open `ReelTones-Sampler.html`. No server or installation required for the built file.

## Inside the full editor

[![Studio preview with the Harbor reel loop, waveform and four controls](studio.png)](https://reeltones.itch.io/fishing-sfx-studio)

Try the Harbor reel at speed 54, tension 51, weight 64 and seed 29 to recreate the included loop. Use **Variation** for the next seed and **Save WAV** to export it. The editor is part of the [full download on itch.io](https://reeltones.itch.io/fishing-sfx-studio).

## Need a different sound?

[Describe the cue](https://github.com/AndyKimHunnyLeo/reeltones-sampler/issues/new?template=sound-request.yml) and how it fits your game. The form accepts suggestions and paid briefs that allow AI-assisted sound design. Keep contact and payment information private.

## Usage

Use the example code and three individual effects in personal or commercial games and apps, with no credit required. Do not redistribute the sounds as standalone assets. The mix is for preview only. See [sound terms](SOUNDS.txt).

Created with AI assistance. All sounds were synthesized with code using oscillators, envelopes and noise.
