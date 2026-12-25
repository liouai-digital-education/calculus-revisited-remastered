"""
Lecture 2, sequence 12 - Back to s = 16t^2: functions of a real variable, refined to a piecewise function.
Board 2 (right half, top): heading "Functions of a Real Variable", "s = 16t^2", small sketch of a dropped
object above a ground line labelled t_G, and s = { 0, t<0 ; 16t^2, 0<=t<=t_G ; 16t_G^2, t>t_G }
(with "0<=t<=t_G" and "16t_G^2" underlined on the board).
Source: work/audio.mp3, [875.40 s, 999.40 s], target duration 124.00 s.
Times below are local: t_local = t_abs - 875.40 (faster-whisper word timestamps, work/timestamps.json).

local  | abs     | spoken cue                                                        | visual action
  0.00 | 875.40  | "OK, so far so good."                                             | final state of seg07 on screen
  9.22 | 884.62  | "when we're talking about sets"                                   | Indicate the four set circles
 12.10 | 887.50  | "Now what I'd like to do"                                         | FadeOut all seg07 content
 13.44 | 888.84  | "zero in on our specific calculus of a single variable course"   | title -> "Functions of a real variable"
 26.48 | 901.88  | "Let's go back to s equals 16t squared."                          | Write s = 16t^2
 38.50 | 913.90  | "when we talk about s equals 16t squared"                         | Indicate s = 16t^2
 45.18 | 920.58  | "an object is being held above the ground"                        | Create sketch: ground line, fall line, object dot
 47.68 | 923.08  | "you release the object"                                          | Indicate the dot
 54.84 | 930.24  | "is given by s equals 16t squared"                                | Indicate s = 16t^2
 69.26 | 944.66  | "that object is falling"                                          | Indicate the fall line
 71.90 | 947.30  | "Perhaps what we should have said was this"                       | Write "s = {"
 73.62 | 949.02  | "until you release the object, it doesn't fall any distance"     | Write "0, t<0"
 84.10 | 959.50  | "a distance s given by 16t squared"                               | Write "16t^2,"
 89.34 | 964.74  | "Let's call t sub g the time at which this thing hits the ground" | Write label t_G on the sketch
 92.32 | 967.72  | "hits the ground"                                                 | Indicate ground line
101.30 | 976.70  | "only when t is between 0 and t sub g"                            | Write "0 <= t <= t_G", then underline
113.02 | 988.42  | "for any time after t sub g"                                      | Write "t > t_G"
116.08 | 991.48  | "is 16t sub g squared"                                            | Write "16t_G^2,", then underline
121.70 | 997.10  | "and it stays there."                                             | gold box around the piecewise definition
124.00 | 999.40  | (start of segment 09: "If we wanted to graph this")              | end

Off-board / spoken only (to report): the physical assumptions (no air resistance, distance in feet after
t seconds) are spoken only and NOT shown. The sketch omits a small illegible mark near the top of the
board's vertical line (possibly a little arrow). Exact timing of the two board underlines is unknown:
they are drawn at the moments of spoken emphasis.
The right half of the frame is left empty for the graph of s (segment 09).

Revised after review (2026-12-24); this overrides the table above:
- the ball really falls (distance proportional to t^2): at 49.0, at 68.4, then in slow motion from
  79.4 to 88.4 while the professor describes the fall ("until it hits the ground");
- the formulas are no longer underlined: a light zoom (Indicate) marks them instead.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 875.40        # absolute start of the sequence in audio.mp3
DURATION = 124.00  # 999.40 - 875.40


class Lecture02Seg08(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg07 ----
        prev = final_state(__file__, 7)
        self.add(*prev.mobjects)
        head4 = prev.head

        # ---- Closing the set-language part ----
        # 884.62 "when we're talking about sets"
        self.cue(9.22, 10.22, Indicate(prev.keep.circles, color=BUILD, scale_factor=1.05))
        # 887.50 "Now what I'd like to do"
        self.cue(12.10, 12.60, *[FadeOut(m) for m in others(self, head4)])
        # 888.84 "zero in on our specific calculus of a single variable course"
        head5 = title("Functions of a real variable")
        self.cue(13.44, 14.64, FadeTransform(head4, head5))

        # ---- Our old friend s = 16t^2 ----
        eq = formula("s", "=", "16t^2", size=F_MAIN).move_to(np.array([-4.3, 1.55, 0]))
        # 901.88 "Let's go back to s equals 16t squared."
        self.cue(26.48, 27.98, Write(eq))
        # 913.90 "when we talk about s equals 16t squared"
        self.cue(38.50, 39.50, Indicate(eq, color=GOLD_T, scale_factor=1.1))

        # Sketch (board): object above a ground line, fall line, label t_G
        gx, gy, top = -1.75, 0.55, 2.2
        ground = Line(np.array([gx - 0.95, gy, 0]), np.array([gx + 0.95, gy, 0]),
                      color=MUTED, stroke_width=W_CURVE - 1)
        fall = Line(np.array([gx, top, 0]), np.array([gx, gy, 0]), color=MUTED, stroke_width=W_AXIS)
        ball_r = 0.12
        high, low = np.array([gx, top, 0]), np.array([gx, gy + ball_r, 0])
        obj = Dot(high, radius=ball_r, color=INK)

        def drop(seconds):
            """Chute s = 16t^2 : distance proportionnelle au carre du temps."""
            return obj.animate(run_time=seconds, rate_func=lambda t: t ** 2).move_to(low)

        # 920.58 "an object is being held above the ground"
        self.cue(45.18, 46.68, Create(ground), Create(fall), FadeIn(obj))
        # 923.08 "you release the object, and the distance s that the object falls"
        self.cue(47.68, 48.48, Indicate(obj, color=BUILD, scale_factor=1.6))
        self.until(49.00)
        self.play(drop(2.0))
        # 930.24 "is given by s equals 16t squared"
        self.cue(54.84, 55.84, Indicate(eq, color=GOLD_T, scale_factor=1.1))
        # back in the hand, then 943.20 "in which that object is falling"
        self.cue(63.00, 63.80, obj.animate.move_to(high))
        self.until(68.40)
        self.play(drop(2.0))
        self.cue(71.00, 71.80, obj.animate.move_to(high))

        # ---- Piecewise definition (glyph indices checked: brace 2-6) ----
        pw = MathTex(r"s=\begin{cases}0, & t<0\\ 16t^2, & 0\le t\le t_G\\ 16t_G^2, & t>t_G\end{cases}",
                     font_size=F_MAIN, color=INK)
        pw.move_to(np.array([-2.8, -1.0, 0]))
        g = pw[0]
        lhs, row1 = g[0:7], g[7:12]
        val2, cond2 = g[12:17], g[17:23]
        val3, cond3 = g[23:29], g[29:33]
        tg = formula("t_G", size=F_LABEL).next_to(np.array([gx, gy, 0]), UR, buff=0.12).shift(RIGHT * 0.18)

        # 947.30 "Perhaps what we should have said was this"
        self.cue(71.90, 72.90, Write(lhs))
        # 949.02 "until you release the object, it doesn't fall any distance at all"
        self.cue(73.62, 75.12, Write(row1))
        # 953.68 "from the instant you release it, it starts to fall ... until it hits the ground"
        # (slow motion, during the whole sentence) ; 959.50 "a distance s given by 16t squared"
        self.until(79.40)
        self.play(drop(9.0), Succession(Wait(4.70), Write(val2, run_time=1.0)))
        # 964.74 "Let's call t sub g the time at which this thing hits the ground"
        self.cue(89.34, 90.14, Write(tg))
        # 967.72 "hits the ground"
        self.cue(92.32, 93.32, Indicate(ground, color=BUILD, scale_factor=1.0))
        # 976.70 "only when t is between 0 and t sub g"
        self.cue(101.30, 102.80, Write(cond2))
        self.cue(102.90, 103.90, Indicate(cond2, color=BUILD, scale_factor=1.12))
        # 988.42 "for any time after t sub g"
        self.cue(113.02, 114.22, Write(cond3))
        # 991.48 "is 16t sub g squared"
        self.cue(116.08, 117.58, Write(val3))
        self.cue(117.70, 118.70, Indicate(val3[0:5], color=BUILD, scale_factor=1.12))
        # 997.10 "and it stays there."
        self.cue(121.70, 122.70, Create(boxed(pw)))

        self.head = head5
        self.keep = SimpleNamespace(eq=eq, pw=pw)
        self.until(DURATION)
