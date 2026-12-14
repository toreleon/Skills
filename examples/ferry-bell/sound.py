"""Make a 48 kHz guide track from the same timing report as the shot."""
from array import array
from pathlib import Path
import sys
import json
import math
import random
import wave

folder = Path(sys.argv[1])
report = json.loads((folder/'review.json').read_text())
rate = 48000
noise = random.Random(14)
pcm = array('h')
wind = 0.
for i in range(round(rate*report['frames']/report['fps'])):
    t = (i-report['sample'])/rate
    wind = .975*wind + .025*noise.uniform(-1,1)
    sample = wind*.14
    if -.68 < t < 0:
        sample += wind*.36*math.sin(math.pi*(t+.68)/.68)**2
    if t >= 0:
        sound = sum(gain*math.exp(-decay*t)*math.sin(math.tau*freq*t)
                    for freq, gain, decay in [(224,.26,1.65), (226,.10,1.75),
                                             (450,.16,1.9), (613,.13,2.28),
                                             (904,.087,3.7), (1361,.05,5.5)])
        sample += sound*min(1,t/.003)+noise.uniform(-.12,.12)*math.exp(-95*t)
    fade = min(1, i/4800, (report['frames']/report['fps']-i/rate)/.23)
    pcm.append(round(32767*math.tanh(sample)*fade))
if sys.byteorder == 'big':
    pcm.byteswap()
with wave.open(str(folder/'guide.wav'),'wb') as f:
    f.setparams((1,2,rate,len(pcm),'NONE','NONE'))
    f.writeframes(pcm.tobytes())
