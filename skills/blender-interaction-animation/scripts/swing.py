"""Sample a driven hinge with a hard stop and damped release. Angles in radians."""
import math
from dataclasses import dataclass, asdict
import json


@dataclass(frozen=True)
class Swing:
    stop: float = .40
    start: int = 18
    impact: int = 36
    release: int = 50
    fps: int = 24
    frequency: float = 1.25
    damping: float = 2.25

    def __post_init__(self):
        if not (self.start < self.impact <= self.release):
            raise ValueError("Order the start, impact and release frames")
        if not (self.fps > 0 and self.frequency > 0 and self.damping > 0
                and math.isfinite(self.stop) and self.stop != 0):
            raise ValueError("Invalid hinge parameters")

    def drive(self, strength):
        """Normalized gesture. A caller can send the actual pull distance."""
        return self.stop * min(1., max(0., strength))

    def settle(self, seconds, strength=1.):
        """Underdamped motion with zero initial velocity for release from rest."""
        t = max(0., seconds)
        w = math.tau * self.frequency
        return (self.drive(strength) * math.exp(-self.damping*t)
                * (math.cos(w*t) + self.damping/w * math.sin(w*t)))

    def angle(self, frame):
        if frame <= self.start:
            return 0.
        if frame < self.impact:
            u = (frame - self.start) / (self.impact - self.start)
            return self.drive(u*u)
        if frame <= self.release:
            return self.stop
        return self.settle((frame-self.release)/self.fps)

    def sample_index(self, frame, rate=48000, first=1):
        if frame < first or rate <= 0:
            raise ValueError("Invalid audio range")
        return round((frame-first)*rate/self.fps)


if __name__ == "__main__":
    s = Swing()
    print(json.dumps(dict(settings=asdict(s), hit_sample=s.sample_index(s.impact),
                          radians=[s.angle(f) for f in range(1, 97)])))
