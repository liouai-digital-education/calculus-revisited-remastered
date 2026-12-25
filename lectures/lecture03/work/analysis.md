# Pedagogical Analysis — Lecture 3 "Inverse Functions"

## 1. Metadata

- **Source**: MIT OCW, *MITRES18_006F10*, sequence 26_0103 (Herbert Gross, *Calculus Revisited*, lecture 3). Title spoken ("our lecture today is entitled inverse functions", T:L9), written on Board 1 and shown on the OCW card ("Part I: Sets, Functions, and Limits — Lecture 3: Inverse Functions").
- **Professor**: Herbert Gross ("HERBERT GROSS:" in the transcript).
- **Video duration**: 2438.38 s (40:38), measured with ffprobe on `source/MITRES18_006F10_26_0103_300k.mp4`.
- **Opening credits**: the OCW announcer speaks from 0.00 to 19.08 s. MIT title cards follow ("Center for Advanced Engineering Study", "Calculus Revisited", "Herbert Gross, Senior Lecturer"), then a dissolve to the professor at about 29 s. **The lecture speech starts at 30.22 s** ("Hi.").
- **Speech end**: **the lecture speech ends at 2415.22 s** by timestamps.json ("Well, until next time, goodbye."). In the audio, "goodbye" is audible until about 2415.42 s, so an `end` of about 2415.5 avoids clipping it. The picture fades out around 2416 s. **The closing credits start at 2417.72 s** (announcer: "Funding for the publication of this video…").
- **Files used**:
  - `work/transcript.txt`, cleaned from `source/lecture3-transcript.pdf`. References are written **T:Lnn**, the line numbers in transcript.txt.
  - `work/timestamps.json`: 741 faster-whisper segments. All start times below come from it.
  - **Boards**: `source/Lecture Notes for Part I.pdf`, 2 pages (= `work/boards/board1-1.png` and `board1-2.png`, 1725×1350). **Both pages really are lecture 3**: page 1 is captioned `1.025 Inverse Functions 40 min.`, and all six photos match the transcript and the video. No quadrant belongs to another lecture. Page 1 has two photos (right side only; the left side is blank apart from the caption), page 2 has four.
    - **Board 1** = page 1, top: "Inverse Functions" / "Example"
    - **Board 2** = page 1, bottom: circle diagrams / `dom f = [a,b]` and four graphs
    - **Board 3** = page 2, **top-left**: "Aside" / change of axes
    - **Board 4** = page 2, **bottom-left**: rotate and flip, for `y=f(x)` and `y=2x−7`
    - **Board 5** = page 2, **top-right**: `C₁`, `C₂`, mirror proof / `y²=x` and `y=x²`
    - **Board 6** = page 2, **bottom-right**: "Misinterpretation versus Non-Comprehension" / `K₁`, `K₂` and inverses
  - **Video**: sampled every 20 s over its whole length, plus about 120 targeted frames. References are written **V:nnnn** (seconds).

**Essential warning about the photos.** Gross uses two chalks. The second one films **dark**, and in the photos it is almost or completely invisible. Its actual colour cannot be known from black-and-white sources. Gross himself refers to it once, as "the accented piece" (T:L431). It carries much of the content: nearly everything about `f⁻¹`, the counter-example levels `p` and `q`, `y=x`, and `K₂⁻¹`. Those items are legible in the video and are marked **[dark]** below. The photos are also the *final* state of each board, whereas the video gives the order of writing.

**Coordinates.** Values introduced by "≈" were measured on video frames, in arbitrary units with the axes' intersection as origin. They reproduce the shape Gross drew; **they are not values he gives**. Exact values are given without "≈".

## 2. Pedagogical sequence

Times are the `start` of the faster-whisper segment that opens each sequence, in seconds.

| # | Start (s) | Sequence | Board |
|---|---|---|---|
| 1 | 30.22 | Introduction: inverse functions, follow-up to 1:1 and onto | none |
| 2 | 64.52 | "Switch in emphasis": 2+3=5 / 5−3=2; subtraction as inverse of addition | 1 (left) |
| 3 | 167.82 | Same idea: logarithm/exponential, inverse sine/sine; independent vs dependent variable | 1 (left) |
| 4 | 268.24 | Generalization: `y=f(x)` ; `x=f⁻¹(y)` | 1 (right, top) |
| 5 | 298.44 | Example `y=2x−7`: solve for x | 1 (right) |
| 6 | 352.48 | The f-machine run backwards; the name of the input does not matter | 1 (right, box) |
| 7 | 441.40 | Why the notation `f⁻¹`: each machine undoes the other; identity function | 1 (right, bottom) |
| 8 | 587.18 | Circle diagrams: reversing arrowheads requires 1:1 and onto | 2 (left, top) |
| 9 | 683.78 | `f(a)=b`, `g(b)=a`; domain and image exchange | 2 (left, middle) |
| 10 | 723.18 | Listing the domain first: f and f⁻¹ look different | 2 (left, both diagrams) |
| 11 | 834.68 | To graphs: a break in the curve, f is not onto | 2 (right, top) |
| 12 | 904.44 | Curve doubles back, f is not 1:1; conclusion: unbroken and always rising or always falling | 2 (right, middle) |
| 13 | 992.42 | Aside: continuous vs discrete variable | 2 (right, data plot) |
| 14 | 1061.24 | Multi-valued curve as a union of single-valued curves | 3 (left, top) |
| 15 | 1125.04 | Not 1:1: break at horizontal tangents; "the angle whose sine is 1/2" | 3 (left, bottom) |
| 16 | 1236.56 | One curve, two equations: `y=f(x)` / `x=f⁻¹(y)`; `y=10ˣ` / `x=log y` | 3 (right, top) |
| 17 | 1310.34 | Making the input axis horizontal: rotate 90°, then flip | 3 (right, bottom) |
| 18 | 1437.66 | "Semi-concrete illustration": rotate and flip a curve | 4 (left) |
| 19 | 1523.30 | Renaming the axes: `y=f⁻¹(x)` | 4 (left, bottom) |
| 20 | 1574.68 | The same process for the line `y=2x−7` | 4 (right) |
| 21 | 1722.36 | Question: how are the graphs of f and f⁻¹ related on the same axes? | 5 (left top, middle) |
| 22 | 1802.04 | `(x₁,y₁)∈C₁` implies `(y₁,x₁)∈C₂` | 5 (left, top) |
| 23 | 1882.36 | Geometric proof: mirror images in `y=x` | 5 (left bottom, middle) |
| 24 | 1975.18 | Non-invertible case: `y²=x` split into `±√x` | 5 (right, top) |
| 25 | 2052.40 | `y=x²` split into `K₁` and `K₂` | 5 (right, bottom) |
| 26 | 2110.70 | Principal values: "misinterpretation versus non-comprehension"; `y=sin x` | 6 (left) |
| 27 | 2257.68 | Matching pieces: `K₁` with `K₁⁻¹`, `K₂` with `K₂⁻¹` | 6 (right) |
| 28 | 2384.54 | Closing | none |

Detail:

1. **Introduction** (30.22 s). *Motivation.*
   - "it's almost what you could call a natural follow-up to our lecture of last time when we talked briefly about 1:1 and onto functions" (T:L9–10).
   - Inverse functions are "valuable in their own right… a pre-calculus topic", appearing "as early in the curriculum as approximately the first grade" (T:L12–14).
   - Spoken only (medium shot of the professor).

2. **Switch in emphasis** (64.52 s). *Motivation by example.*
   - "inverse functions in plain English, mean that all we've done is made a switch in emphasis" (T:L16–17).
   - "2 plus 3 equals 5, or that 5 minus 3 equals 2. Both of these statements say the same thing, but with a change in emphasis" (T:L19–21).
   - From 110.76 s, subtraction as inverse of addition: "if you know how to add… you automatically know how to subtract" (T:L26–28). Change-making: the clerk "adds onto the amount of the purchase the amount necessary to make up the denomination of the bill" (T:L28–32).
   - From 146.10 s: 5−3 is "That number, which must be added onto 3 to give 5" (T:L34–35).
   - Board 1 (left): `Inverse Functions` (each word underlined), `"Switch in Emphasis"`, `5−3 = 2` with an arrow ↑ under the `2`, `2+3 = 5` with an arrow ↑ under the `5`, `3+(5−3) = 5` with `(5−3)` underlined and `2` written below it.
   - Written live: the two ↑ arrows (after V:80, there by V:~110) and the underline and `2` (V:160).

3. **Logarithms and inverse sine** (167.82 s). *Further examples, vocabulary.*
   - "multiplication and division are inverses of one another" (T:L38–39; not on the board).
   - Log/exponential, from 180.56 s: "if y equals the log of x to the base b, this is a synonym for saying that b to the y equals x… They are paraphrases of one another" (T:L42–48).
   - "which of the two forms we use depends on what problem it is that we're trying to solve" (T:L50–51).
   - Inverse sine, from 228.88 s: "If y equals the inverse sine of x that's the same thing as saying that x equals sine y" (T:L53–55).
   - From 250.94 s: in one case x is the independent variable and y the dependent one; in the other the roles are exchanged (T:L58–61).
   - Board 1 (left): `y = log_b x ; bʸ = x` and `y = sin⁻¹x ; x = sin y`. The emphasized variable is double-underlined live: `y` then `x` in each pair.

4. **Generalization** (268.24 s). *Definition (notation).*
   - "If y equals f of x… where y is being emphasized, the dependent variable. If we wish to switch the emphasis, then we write x equals f inverse of y… it's the function which in a sense, inverts the roles of x and y" (T:L63–66).
   - Board 1 (right, top): `y = f(x) ; x = f⁻¹(y)`.

5. **Example `y=2x−7`** (298.44 s). *Worked example.*
   - "early in our high school career we were finding inverse functions as soon as… someone were to… say solve for x in terms of y" (T:L70–72).
   - "x equals f inverse of y. And f inverse of y is just y plus 7 over 2. Notice again… How one undoes the other" (T:L74–75).
   - Board 1 (right): `Example` (underlined), `→ y = 2x−7 ; y = f(x) = 2x−7`, and below `x = (y+7)/2 ; x = f⁻¹(y) = (y+7)/2`. The arrow → and a vertical double arrow ↕ between the two left-hand equations are added live (V:320–340). The steps of the solution are neither spoken nor written.

6. **Function machine** (352.48 s). *Geometric/mechanical interpretation.*
   - "the input is x and the output will be twice x minus 7" (T:L77–79).
   - From 368.38 s, roles reversed: "The input is y, the output is y plus 7 over 2" (T:L81–84).
   - From 393.30 s, the naming question: "could we have called this x and called this x plus 7 over 2?… what we call the name of the input should not affect how the machine behaves" (T:L84–92).
   - Board 1 (right): one box, two directions.
     - Upper half, left to right: arrow in labelled `x` [dark] above, `input` below; `f-machine` in the box; arrow out labelled `2x−7` [dark] above, `output` below.
     - Lower half, right to left, all [dark]: arrow into the right side labelled `y`; `f⁻¹ machine` in the box; arrow out of the left side labelled `(y+7)/2`.
     - Added live in white at about V:430: `x` under the `y` on the right, `(x+7)/2` under the `(y+7)/2` on the left.

7. **Why `f⁻¹`** (441.40 s). *Derivation / aside.*
   - Run c through f: 2c−7. "adds 7 onto any input and then divides that result by 2… 2c minus 7 plus 7 over 2 equals c… the f inverse machine undoes the f machine" (T:L97–103).
   - From 502.44 s, composition: "f followed by f inverse, f inverse following f… gives you what we can call the identity function" (T:L105–108).
   - From 540.44 s, the other order: d gives (d+7)/2, then "f of f inverse of d gives me d back again" (T:L110–118). Here, unlike the general case of lecture 2, both orders give the identity.
   - Board 1 (right, bottom), two chains:
     - `c —f→ 2c−7 —f⁻¹→ ((2c−7)+7)/2 = c` (`2c−7` underlined)
     - `d —f⁻¹→ (d+7)/2 —f→ 2((d+7)/2)−7 = d`
     - `= c` and `= d` are added live, as is the column to the left: `f⁻¹∘f = Idnt` (V:527), `f⁻¹(f(c)) = c` (V:540), `f(f⁻¹(d)) = d` (V:573).

8. **Inverse needs 1:1 and onto** (587.18 s). *Recap of lecture 2 + counter-examples.*
   - "unless our function is both 1:1 and onto, we do not have an inverse function" (T:L121–122).
   - "the inverse function is defined by reversing the input and the output… we reverse the sense of our arrows" (T:L124–126).
   - Not onto, from 635.38 s: the inverse "would not be defined on all of B" (T:L127–129).
   - Not 1:1, from 654.52 s: "the resulting function would not be single-valued" (T:L131–133).
   - Board 2 (left, top), circles `A` and `B`, 4 crosses each, numbered here from top to bottom:
     - f (label `f` above, white arrows): **A1→B2, A2→B4, A3→B1, A4→B3**. A2 is labelled `a`, B4 is labelled `b`.
     - Reversed arrowheads [dark] at the A end of the same four arrows, with the label `g=f⁻¹` [dark] under them.
     - An **extra cross in B with no arrow** [dark], at the right of the circle, drawn at about V:610 to illustrate "not onto". It stays on the board and is not part of the 1:1-onto example.
   - The many-to-one case is only gestured with the hand (V:660); nothing is drawn.

9. **Notation, domain and image** (683.78 s). *Definition / notation.*
   - "f of a equals b. That the image of a under f is b… if I called g the function that I get when I reversed the arrowheads, g of b equals a. And g is what I'm calling f inverse" (T:L138–141).
   - "the domain of f is equal to the image of f inverse. And that's A. The image of f is the same as the domain of f inverse. And that's B" (T:L141–142).
   - Board 2 (left): `f(a)=b`; `{ g(b)=a ; f⁻¹(b)=a` (brace); `dom f = Im f⁻¹ = A`; `Im f = dom f⁻¹ = B`.

10. **Domain listed first** (723.18 s). *Counter-intuitive example.*
    - "suppose you insist that the domain be listed first… why don't we list B first" (T:L146–148).
    - "the first element listed in B comes from the third element listed in A" (T:L152).
    - From 777.76 s: "if you couldn't see these labels… they wouldn't look anything at all alike" (T:L154–157).
    - "f inverse causes the first two elements in here to sort of crisscross… and the second two… in terms of f, it's the second and third that crisscross and the first and fourth that don't intersect" (T:L158–161).
    - Board 2 (left, bottom), circles `B` (left) and `A` (right), label `g=f⁻¹` in white: **B1→A3, B2→A1, B3→A4, B4→A2** (B4 = `b`, A2 = `a`). This is exactly the inverse of the upper diagram.
    - During 784–792 s he **strikes out the four letters** `A`, `B`, `B`, `A` to simulate "couldn't see these labels" (compare V:765 with V:795). The strikes explain the scribbled letters in the photo.

11. **Break in the curve: not onto** (834.68 s; the setting starts at 845.68 s, the graph at 868.10 s). *Counter-example, geometric.*
    - "a function f whose domain is the closed interval from a to b and whose range is the closed interval from… c to d… under what conditions will f possess an inverse function?" (T:L168–171).
    - "given this number p… between c and d, there is no element of the domain that maps into p… if there is a break in the curve, the function is not onto" (T:L175–178).
    - Board 2 (right, top): `dom f = [a,b]`, `Range f = [c,d]` with a closing brace on the right (brace visible in the video only).
    - **Graph**: two rising arcs. Lower: ≈(2.0, 1.2) = (a,c) to ≈(4.2, 2.0). Upper: ≈(4.2, 4.3) to ≈(6.2, 5.6) = (b,d). Dashed verticals at a, at the break (through the gap) and at b; dashed horizontals at c and d. Horizontal line [dark] at level `p` ≈3.2, inside the gap, meeting neither arc. Labels `a`, `b`, `c`, `d`, `p`, `y=f(x)`; caption `f is not onto`, underlined.
    - No open or closed endpoint marks at the break: the drawing does not say which value f takes there.

12. **Doubling back: not 1:1** (904.44 s; conclusion at 969.06 s). *Counter-example, then result.*
    - "Pick any part where the curve doubles back… Call that point q… both f of x1 and f of x2 equal q… even though x1 is unequal to x2" (T:L180–189).
    - **Result**: "if our curve is unbroken, then the only way our function can have an inverse function is that the curve must either always be rising or always be falling" (T:L190–192).
    - Board 2 (right, middle). **Graph**: starts at ≈(0.6, 0.9) = (a,c), rises to a maximum of height d at ≈(4.2, 4.5), falls to ≈(6.4, 3.1) at x=b. Dashed line at d; dashed verticals at a and b. Horizontal line [dark] at level `q` ≈3.8, cutting the curve at x₁≈2.8 and x₂≈5.8; dashed verticals [dark] from those points to the axis. Labels `x₁`, `x₂` and small up-arrowheads on the two verticals are added live (V:940–966), then `f(x₁)=f(x₂), x₁≠x₂` above. Caption `f is not 1-1`, underlined.
    - Below it, for the conclusion (V:990): axes and a single rising, slightly convex arc in the first quadrant, labelled `y=f(x)`. The "always falling" case is not drawn.

13. **Continuous vs discrete** (992.42 s). *Aside / counter-example.*
    - A continuous variable is "defined on a whole interval"; a discrete one is "where you get isolated pieces of data" (T:L194–196).
    - "the data can double back without the function being multi-valued… no two different pieces of data have the same y-coordinate" (T:L198–205).
    - Proviso: "it is possible that another piece of data will have the same coordinate" (T:L205–206).
    - Board 2 (right, bottom). **Graph**: axes and six crosses ≈(1.0, 1.4), (2.1, 3.8), (3.7, 6.3), (5.1, 5.1), (5.5, 2.6), (5.9, 0), the last one on the x-axis. Live: a horizontal line [dark] through the second cross (V:1035), `q` on the y-axis, then an extra cross [dark] on that line at ≈(7.5, 3.8) for the proviso (V:1052).

14. **Multi-valued to single-valued** (1061.24 s; answer at 1086.44 s). *Generalization.*
    - "if you have a smooth curve, we can always break down a multi-valued function into a union of single-valued functions" (T:L212–214).
    - "take the points at which I have vertical tangents and break the curve up… each of the curves c1, c2, and c3 are either always rising or always falling" (T:L216–219).
    - Board 3 (left, top): `Aside:` underlined, `C = C₁ ∪ C₂ ∪ C₃`.
    - **Graph**: S-shaped curve labelled `y=f(x): C`. Start ≈(0.6, 0.7), goes right and up to a vertical tangent at ≈(6.1, 2.2), back left and up to a second vertical tangent at ≈(0.9, 3.8), then right and up to ≈(7.1, 5.3). C₁ = lower branch (rising), C₂ = middle (falling), C₃ = upper (rising). Labels `C₁`, `C₂`, `C₃` and the short cut marks at the two tangent points are [dark]. White hatch marks are added on C₁ and C₃, the rising branches, at about V:1115–1122.

15. **Not 1:1 to 1:1 pieces; sin⁻¹ ½** (1125.04 s; the sine at 1191.98 s). *Generalization + example.*
    - "if a function is multi-valued the inverse function cannot be 1:1" (T:L220–223).
    - "take the points at which horizontal tangents occur… break the curve down into a union of 1:1 functions" (T:L224–226).
    - "The hardship": starting from a y-value, "it's rather difficult unless you invent some scheme to know which of the points… you want to single out" (T:L227–229).
    - "I am thinking of the angle whose sine is 1/2" has infinitely many answers; with "between minus 90 degrees and plus 90 degrees… the angle must be 30 degrees" (T:L231–237).
    - Board 3 (left, bottom). **Graph**: start ≈(0.2, 1.0), maximum ≈(2.4, 4.1), minimum ≈(4.4, 1.7), higher maximum ≈(7.5, 4.9), then a steep fall through the x-axis at ≈(10.3, 0) to ≈(11.4, −4.9). Dots [dark] at the three horizontal tangents. Horizontal line at level `p` ≈3.1, which cuts the curve **four** times (x ≈1.2, 3.5, 5.9, 9.7). Live: hatch marks on the first pieces (V:1165–1177), then verticals from the first three intersections down to `x₁`, `x₂`, `x₃` (V:1186–1196). The fourth intersection is not labelled.
    - Below: `sin⁻¹ ½ = ?`. The restriction to ±90° and the answer 30° are spoken only.

16. **One curve, two equations** (1236.56 s). *Concept.*
    - "a curve which is continuous and always rising. So I can talk about the inverse function" (T:L242–243).
    - "Suppose the curve happened to represent y equals 10 to the x. Then… x equals log y… you don't usually write base 10" (T:L247–249).
    - "if I start with x1, by going this way, my function determines the output y1. Inversely, if I start with y1 and reverse the arrows, I wind up with x1" (T:L251–254).
    - Board 3 (right, top): `y=f(x)`, `x=f⁻¹(y)` [dark]; `{ y=10ˣ ; x=log y` (second line [dark]), with the subscript `10` added live under `log` (V:~1270). `y` and `x` are double-underlined and a brace added at the end (V:~1308).
    - **Graph**: convex rising curve in the first quadrant, from ≈(0.4, 1.3) through (x₁,y₁) ≈(4.3, 4.2) to ≈(5.9, 8.8). Path x₁ ↑ curve ← y₁ with white arrows (up, then left). Opposite arrowheads [dark] on the same segments: right near y₁, down near x₁.

17. **Reorienting the axes** (1310.34 s). *Geometric construction.*
    - "I'm not used to looking at the input being along the vertical axis… given this graph, how do you arrive at this one?" (T:L255–260).
    - From 1344.20 s: a positive 90° rotation puts the x-axis "the way we want it, but the y-axis would now have the opposite sense" (T:L262–267).
    - "Flip with respect to the x-axis. That means fold this thing over" (T:L269–272).
    - From 1410.44 s: "if we don't insist on this, there is no reason why we have to use two separate diagrams" (T:L272–276).
    - Board 3 (right, bottom), axes only, no curve:
      - Target, on the left: x up, y to the right, with `?`.
      - Column with a large brace: (i) usual axes, y up and x right, with a counter-clockwise arc from the x-axis to the y-axis labelled `90°` (drawn live, V:1360); (ii) x up, **y pointing left**; (iii) x up, y pointing right. Between (ii) and (iii), written live (V:1385–1392): `"flip" wrt. x-axis`.
    - Animation point: after the rotation the x-axis is **vertical**, so "flip with respect to the x-axis" is a left-right mirror on screen.

18. **Semi-concrete illustration** (1437.66 s). *Example.*
    - "how I shift my axes will not change this equation. But what the picture of this equation looks like will certainly depend on how I orient my axes" (T:L281–283).
    - "rotate this thing, through 90 degrees… Flip this with respect to the x-axis… x equals f inverse of y here and x equals f inverse of y here are the same equation" (T:L285–291).
    - Board 4 (left), three stacked graphs, each curve ending in an arrowhead:
      - (i) y up, x right: from the origin, convex, rising steeply. Labels `y=f(x)` and `x=f⁻¹(y)` [dark, wavy white underline], with a brace.
      - (ii) x up, y left: the same curve turned +90°, from the origin up and to the left, flattening.
      - (iii) x up, y right: from the origin up and to the right, concave, flattening. Label `x=f⁻¹(y)`, underlined.
      - If (i) is modelled as (t, φ(t)), screen positions are (i) (t, φ), (ii) (−φ, t), (iii) (φ, t).

19. **Renaming the axes** (1523.30 s). *Notation refinement.*
    - "What's in a name? Why don't we always agree to call the horizontal axis the x-axis… now this becomes y equals f inverse of x. This is an important thing to notice" (T:L293–297).
    - "the whole thing comes about only when you insist on how you want your axes oriented" (T:L299–302).
    - Board 4 (left, bottom), all [dark]: `(y)` beside the vertical `x`, `(x)` under the horizontal `y`, and `y=f⁻¹(x)` above `x=f⁻¹(y)`. A long curved double arrow joins `y=f(x)` in (i) to `y=f⁻¹(x)` in (iii) (drawn live, by V:1565).

20. **The line `y=2x−7`** (1574.68 s). *Worked example.*
    - With the same axes, `y=2x−7` and `x=(y+7)/2` are "two different names for the same line" (T:L305–309).
    - "I rotate it through a positive 90 degrees… I flip it with respect to the x-axis" (T:L313–315).
    - After renaming: "y equals x plus 7 over 2… these two equations are inverses of one another" (T:L317–322).
    - Check, from 1685.30 s: "twice the output here, and subtract 7, your original input returns" (T:L324–328).
    - Board 4 (right): `y=2x−7`, `x=(y+7)/2` with a brace, then three graphs, joined by curved arrows drawn live (V:1637–1645):
      - (i) y up, x right: line through `(7/2, 0)` and `(0, −7)`, both labelled. Labels `y=2x−7` (boxed later) and `x=(y+7)/2` [dark].
      - (ii) x up, y **left**: falling line on screen; crosses the vertical x-axis at x=7/2 and the horizontal axis at y=−7, which is to the **right** of the origin. The points are not labelled.
      - (iii) x up `(y)` [dark], y right `(x)` [dark]: rising line through `(−7, 0)` and `(0, 7/2)`, both labelled as (horizontal, vertical). Labels `x=(y+7)/2` and `y=(x+7)/2` [dark, boxed later].
    - The boxes and the curved double arrow linking the formulas of (i) and (iii) are drawn by V:1682. **In the photo the lower box looks empty**; it contains `y=(x+7)/2`.

21. **How are the two graphs related?** (1722.36 s). *Question.*
    - "granted that the function and its inverse are different functions, they are somewhat related. They're not random" (T:L330–333).
    - "I am not saying x equals f inverse of y here. I'm saying suppose I have the curve y equals f of x and also the curve y equals f inverse of x" (T:L335–340).
    - From 1778.00 s, he points at the case of the two lines (T:L342–346).
    - Board 5 (left, top): `C₁: y=f(x)` and `C₂: y=f⁻¹(x)`. The three-line graph (middle) is pointed at; see sequence 23.

22. **`(x₁,y₁)` and `(y₁,x₁)`** (1802.04 s). *Derivation, analytic.*
    - "By definition of c1, that says that y1 is f of x1… x1 is f inverse of y1" (T:L346–350).
    - "the input y1 maps into the output x1… y1 comma x1 belongs to the curve c2" (T:L352–356).
    - Board 5 (left): `(x₁,y₁) ∈ C₁ →`, `y₁ = f(x₁) →`, `x₁ = f⁻¹(y₁) →`, `(y₁,x₁) ∈ C₂` (∈ is written like ε). To the right, live: `x₁ ⇄ y₁`, with `f` over the right arrow and `f⁻¹` under the left arrow. Also live: underlines on `x₁` and `f⁻¹(y₁)`, a small arrow from `x₁` to the second coordinate, an arrow ↑ under the first coordinate `y₁`, and subscripts turning `C₁: y=f(x)` into `y₁=f(x₁)`.

23. **Mirror images in `y=x`** (1882.36 s). *Proof, geometric.*
    - "a couple of congruent triangles here. This length equals this length. This angle equals this angle… This makes triangle OPQ isosceles" (T:L358–361).
    - "The angle bisector of an isosceles triangle is the perpendicular bisector of the base… That makes this a 45 degree angle… the line that I've drawn is indeed, y equals x" (T:L361–366).
    - **Result**, from 1940.78 s: "the curve c1 and c2 are… mirror images of one another with respect to the line y equals x" (T:L366–372).
    - Board 5 (left, bottom). **Diagram**, with y₁ < x₁, both positive:
      - `Q(x₁,y₁)` ≈(7.1, 4.0) and `P(y₁,x₁)` ≈(3.4, 8.0). For an exact figure take for instance Q=(7.5, 3.7), P=(3.7, 7.5).
      - White: vertical from Q down to the x-axis (length y₁); horizontal from the y-axis to P (length y₁).
      - [dark]: segments `OP`, `OQ`, `PQ`.
      - Live, in order: equal-length ticks on OP and OQ (V:~1898); arcs for the equal angles between OP and the y-axis and between OQ and the x-axis; letters `P`, `Q`, `O`; the bisector of angle POQ from O to PQ, with a right-angle mark (V:~1912–1927); marks `x` in the two half-angles, a larger arc for the 45° angle; the bisector prolonged below O and labelled `y=x` (V:1932–1938).
      - "45°" is **not** written.
    - Board 5 (middle). **Graph**: `y=2x−7` through (7/2,0) and (0,−7); `y=(x+7)/2` through (−7,0) and (0,7/2); `y=x` [dark]. The three lines meet at (7,7) (true value, not mentioned or labelled by Gross).

24. **`y²=x`** (1975.18 s; "What if you have a function which is non-invertible?" at 1988.94 s). *Counter-example and fix.*
    - "when y equals the square root of x, why do we have this convention that we take the positive square root?" (T:L376–380).
    - "One value of x yields two values of y… we break this curve down into two pieces… we broke this thing off at the point of vertical tangency" (T:L380–388).
    - Board 5 (right, top): `y=√x=±√x`, `y²=x`.
    - **Graph**: parabola opening right, vertex at O. Upper half `C₁`, `y=+√x`, always rising; lower half `C₂`, `y=−√x`, always falling. A vertical white segment at one x>0 joining both halves is added live (V:~2027).

25. **`y=x²`** (2052.40 s). *Counter-example and fix.*
    - "if y1 is positive, there are two different values of x which yield this particular result" (T:L392–394).
    - "Call one of these curves k1… y equals x squared, where x is non-negative… k2 will be… its domain is the negative values of x" (T:L394–398).
    - Board 5 (right, bottom): `K₁: y=x², x≥0` (`x≥0` underlined), `K₂: y=x², x<0`.
    - **Graph**: parabola, vertex at O, `y=x²`, right half `K₁`, left half `K₂`. From `y₁` on the y-axis: segment right to the curve, then down to `x₂`; segment left [dark] to the curve, then down to `x₁`; arrows follow this direction. So **x₁ is negative and x₂ positive**, x₁=−√y₁, x₂=+√y₁. The photo also shows hatch marks on both halves.

26. **Principal values and `sin x`** (2110.70 s; the cliché at 2125.20 s, sine at 2145.20 s). *Concept + example.*
    - "which of these two halves do we use? And this is where the word principal values comes in" (T:L400–401).
    - "misinterpretation versus non-comprehension… If you don't understand what something means, there's no danger you're going to misinterpret it. The danger is when you think that you know what something means" (T:L401–406).
    - "find the angle whose sine is 1/2… I can find all sorts of candidates" (T:L406–411). "this curve union this one. Union this one…" (T:L411–413).
    - Each piece is "onto the range from minus 1 to 1 and on that range they are also 1:1" (T:L415–418).
    - "it's not so crucial whether you take this particular one or… this particular piece… unless you hear from me to the contrary, let's always agree that this is the little piece of the curve that we're talking about" (T:L420–424).
    - "for an inverse function to exist, we must be able to back map" (T:L424–427).
    - Board 6 (left): `Misinterpretation versus Non-Comprehension` (three lines).
    - **Graph** `y=sin x`, drawn from the trough at −π/2 to the trough at 7π/2; horizontal lines at `1` and `−1`. No x-value is written on the board; the values here are mathematical. Live, in order:
      - Line `½` and crosses at its four intersections (π/6, 5π/6, 13π/6, 17π/6), V:2155–2168.
      - Cut marks at the extrema (−π/2, π/2, 3π/2, 5π/2), V:2174–2185, giving four pieces: [−π/2,π/2], [π/2,3π/2], [3π/2,5π/2], [5π/2,7π/2].
      - `1` and `−1` on the axis, V:~2193.
      - The pieces [−π/2,π/2] (in white) and [3π/2,5π/2] (in [dark]) singled out, at "this particular one… this particular piece", V:2212–2222; both are pointed at again at V:2232–2234.
      - Downward arrows from the crosses to the line y=−1, during "back map" (V:2255). The photo shows all four.

27. **Matching the pieces** (2257.68 s). *Synthesis example.*
    - "The accented piece being k2, the non-accented piece being k1… the inverse of k1 is this curve here, which I'll call k1 inverse. The inverse of k2 is this curve here, which I'll call k2 inverse" (T:L429–433).
    - "k1 and k1 inverse are symmetric with respect to this 45 degree line. And similarly, so are k2 and k2 inverse" (T:L434–436).
    - From 2318.68 s, the error: "I must not confuse… k2 and k1 inverse… These two curves together are not symmetric" (T:L436–439). Reason: on one curve x and y are both positive, "that doesn't happen over here" (T:L441–443).
    - "when we break the curve down into 1:1 pieces, we have to make sure that we match these things up properly" (T:L443–448).
    - Board 6 (right): `K₁: y=x², x≥0` and `C₁ y=√x`. **Graph**, axes without arrowheads or letters, four half-parabolas from O, each ending in an arrowhead:
      - `K₁`, `y=x²`, `x≥0`: quadrant I, white.
      - `K₁⁻¹`, `y=+√x`: quadrant I, white.
      - `K₂` [dark]: `y=x²`, x<0, quadrant II.
      - `K₂⁻¹` [dark]: `y=−√x`, x>0, quadrant IV. The formula is not written.
      - `y=x` [dark]: solid in quadrant I between K₁ and K₁⁻¹, dashed in quadrant III.
      - K₁ and K₁⁻¹ cross at (1,1) (not labelled).
      - Live: letters `K₁`, `K₂`, `K₁⁻¹`, `K₂⁻¹` (V:2272–2292); white hatch marks on `K₂` and `K₁⁻¹`, the **wrong** pair (V:2326–2338); a vertical arrow from the x-axis up to `K₁⁻¹` (V:~2346) for "x and y are both positive".

28. **Closing** (2384.54 s). *Recap.*
    - "The rest will be taken care of in the exercises in this unit. However, we will return to this point very, very strongly later" (T:L450–452).
    - "a function and its inverse function give us two different ways of expressing the same information. And that we can use whichever one happens to be to our advantage" (T:L452–454).
    - Spoken only. Speech ends at 2415.22 s.

## 3. Mathematical objects manipulated

| Object | Symbolic form (board) | Board | Role / transformation |
|---|---|---|---|
| Addition / subtraction | `5−3=2`, `2+3=5`, `3+(5−3)=5` | 1 | First "switch in emphasis" |
| Log / exponential | `y=log_b x ; bʸ=x` | 1 | Paraphrases; emphasized variable double-underlined |
| Inverse sine / sine | `y=sin⁻¹x ; x=sin y` | 1 | Same |
| Inverse function (notation) | `y=f(x) ; x=f⁻¹(y)` | 1 | General statement |
| Linear example | `y=2x−7`, `x=(y+7)/2`, `f⁻¹(y)=(y+7)/2` | 1, 4, 5 | Solved for x; machine; graph; mirror image |
| Two-way machine | box `f-machine` / `f⁻¹ machine`; `x→2x−7`; `y→(y+7)/2`; then `x→(x+7)/2` | 1 | Reversing input and output; renaming the input |
| Chain from c | `c —f→ 2c−7 —f⁻¹→ ((2c−7)+7)/2 = c` | 1 | f⁻¹ undoes f |
| Chain from d | `d —f⁻¹→ (d+7)/2 —f→ 2((d+7)/2)−7 = d` | 1 | f undoes f⁻¹ |
| Identity | `f⁻¹∘f = Idnt`, `f⁻¹(f(c))=c`, `f(f⁻¹(d))=d` | 1 | Composition in both orders |
| Circle diagram of f | A1→B2, A2(a)→B4(b), A3→B1, A4→B3 | 2 | 1:1 and onto; arrowheads reversed for `g=f⁻¹` |
| Circle diagram of f⁻¹ | B1→A3, B2→A1, B3→A4, B4(b)→A2(a) | 2 | Domain listed first; looks different |
| Inverse on elements | `f(a)=b`, `g(b)=a`, `f⁻¹(b)=a` | 2 | Names g as f⁻¹ |
| Domain / image exchange | `dom f=Im f⁻¹=A`, `Im f=dom f⁻¹=B` | 2 | Review |
| Interval setting | `dom f=[a,b]`, `Range f=[c,d]` | 2 | Conditions for an inverse |
| Broken curve | graph, level `p`, `f is not onto` | 2 | Counter-example to onto |
| Humped curve | graph, level `q`, `f(x₁)=f(x₂), x₁≠x₂`, `f is not 1-1` | 2 | Counter-example to 1:1 |
| Rising curve | graph `y=f(x)` | 2 | Invertible case |
| Data plot | six crosses, level `q`, one added cross | 2 | Discrete data may double back |
| Multi-valued curve | `y=f(x): C`, `C=C₁∪C₂∪C₃` | 3 | Cut at vertical tangents |
| Non-1:1 curve | graph, level `p`, `x₁, x₂, x₃` | 3 | Cut at horizontal tangents |
| Ambiguous angle | `sin⁻¹ ½ = ?` | 3 | Restriction gives 30° (spoken) |
| Exponential curve | `y=10ˣ`, `x=log₁₀ y` | 3 | One curve, two equations |
| Axes transformation | `90°`, `"flip" wrt. x-axis` | 3 | Rotation, then reflection |
| Rotated and flipped curve | `y=f(x)`, `x=f⁻¹(y)`, `y=f⁻¹(x)` | 4 | Three-step picture, then renaming |
| Rotated and flipped line | intercepts `(7/2,0)`, `(0,−7)`; `(−7,0)`, `(0,7/2)` | 4 | Same process, to `y=(x+7)/2` |
| Curves C₁, C₂ | `C₁: y=f(x)`, `C₂: y=f⁻¹(x)` | 5 | `(x₁,y₁)∈C₁` implies `(y₁,x₁)∈C₂` |
| Mirror diagram | `O`, `P(y₁,x₁)`, `Q(x₁,y₁)`, `y=x` | 5 | Isosceles triangle, bisector |
| Sideways parabola | `y=√x=±√x`, `y²=x`, `C₁: y=+√x`, `C₂: y=−√x` | 5 | Cut at the vertical tangent |
| Parabola | `K₁: y=x², x≥0`, `K₂: y=x², x<0` | 5 | Cut at the horizontal tangent |
| Sine curve | `y=sin x`, levels `1`, `½`, `−1` | 6 | Pieces that are 1:1 and onto [−1,1] |
| Inverse pieces | `K₁`, `K₁⁻¹: y=+√x`, `K₂`, `K₂⁻¹`, `y=x` | 6 | Correct and incorrect pairing |

## 4. Concepts explained

- **Inverse as a "switch in emphasis"**
  - A statement and its inverse form are paraphrases: same information, different variable emphasized. The choice "depends on what problem it is that we're trying to solve".
  - It is the thread of the whole lecture, and its last sentence.
  - *Anchor*: T:L16–66, T:L452–454, Board 1 (left).

- **Knowing one gives the other**
  - Subtraction is defined through addition, logarithms through exponents: if we know one, "we automatically can study the other".
  - *Anchor*: T:L26–52, Board 1 (left).

- **f⁻¹ as the function that undoes f (identity under composition)**
  - `f⁻¹∘f` and `f∘f⁻¹` both return the input. This justifies the notation "f to the minus 1".
  - *Anchor*: T:L94–118, Board 1 (right, bottom).

- **The name of the input is irrelevant**
  - `y→(y+7)/2` and `x→(x+7)/2` are the same machine. This prepares the passage from `x=f⁻¹(y)` to `y=f⁻¹(x)`.
  - *Anchor*: T:L84–92 and T:L293–302, Boards 1 and 4.

- **Existence: 1:1 and onto**
  - Set version: reversing arrowheads gives a function on all of B only if f is onto, and a single-valued one only if f is 1:1.
  - Graph version: a break shows "not onto", a doubling back shows "not 1:1". An unbroken curve has an inverse only if it is always rising or always falling.
  - Limits: the argument concerns a function defined on an interval; discrete data may double back and still be 1:1.
  - *Anchor*: T:L120–207, Board 2.

- **Same information, different picture**
  - When the domain is listed first (circles) or put on the horizontal axis (graphs), f and f⁻¹ look different although they carry the same information.
  - *Anchor*: T:L144–166 and T:L255–328, Boards 2, 3, 4.

- **Rotate, flip, rename**
  - A positive 90° rotation makes the input axis horizontal but wrongly directed; a flip about the x-axis corrects the direction. Neither changes the equation `x=f⁻¹(y)`. Renaming the axes gives `y=f⁻¹(x)`.
  - *Anchor*: T:L262–322, Boards 3 (right) and 4.

- **Mirror image in `y=x`**
  - On the same axes, `y=f(x)` and `y=f⁻¹(x)` are symmetric in `y=x`. Analytic half: coordinates are exchanged. Geometric half: in the isosceles triangle OPQ the bisector is the perpendicular bisector of PQ and makes 45° with the axis.
  - *Anchor*: T:L330–372, Board 5.

- **Breaking a curve into invertible pieces**
  - Multi-valued: cut at vertical tangents. Not 1:1: cut at horizontal tangents. The two situations correspond to each other through inversion.
  - *Anchor*: T:L209–229 and T:L374–398, Boards 3 (left) and 5 (right).

- **Principal values as a convention against misinterpretation**
  - Several pieces are equally good (each 1:1 and onto [−1,1]); the choice is "sort of arbitrary" but must be stated, so that one can "back map" without ambiguity.
  - *Anchor*: T:L399–427, Board 6 (left); prepared by T:L231–240, Board 3.

- **Matching a piece with its own inverse**
  - `K₁` goes with `K₁⁻¹`, `K₂` with `K₂⁻¹`. The pair `K₂`, `K₁⁻¹` is not symmetric in `y=x`.
  - *Anchor*: T:L429–448, Board 6 (right).

## 5. Cross-validation notes

**Spoken but on no board** (flag for the animation):

- Seq. 1: the whole introduction.
- Seq. 2: the store, the purchase, the bill and the clerk (change-making). No figure or amount is given.
- Seq. 3: multiplication and division as inverses; "independent variable", "dependent variable".
- Seq. 5: the steps leading from `y=2x−7` to `x=(y+7)/2`.
- Seq. 8: the case of two elements of A sent to the same element of B (gestured only).
- Seq. 12: the "always falling" invertible curve.
- Seq. 14: "why do we always stick to single-valued functions".
- Seq. 15: "between minus 90 degrees and plus 90 degrees" and "30 degrees".
- Seq. 17: the motion itself. The boards show only the successive positions of the axes.
- Seq. 20: the numerical-style check "if you pick a particular value of x and compute y": no value is chosen.
- Seq. 23: "congruent triangles", "isosceles" and "45 degree angle" are not written; they appear only as marks.
- Seq. 26: the words "principal values", "1:1 and onto", "back map".
- Seq. 28: the closing.

**On the boards but not spoken, or spoken differently**:

- Board 3: `x=f⁻¹(y)` is twice read "f inverse y", without "of" (T:L244, T:L250). No difference of meaning.
- Board 1: `Idnt` is Gross's abbreviation for "identity".
- Board 2: `f is not onto`, `f is not 1-1` (written `1-1`; the transcript prints `1:1`).
- Board 3: `p` in the second graph is not named aloud, nor are `x₁`, `x₂`, `x₃`. The level cuts the curve four times but only three points are marked.
- Board 4: the intercepts `(7/2,0)`, `(0,−7)`, `(−7,0)`, `(0,7/2)` are never spoken.
- Board 6: `C₁ y=√x` is never spoken there. It identifies `K₁⁻¹` with the `C₁` of the sideways parabola.

**Names reused with different meanings** (keep the segments visually separate):

- `C₁`, `C₂`: pieces of the S-curve (Board 3), then the curves `y=f(x)` and `y=f⁻¹(x)` (Board 5, left), then the branches `±√x` (Board 5, right).
- `x₁`, `x₂`: Board 2 (humped curve, x₁<x₂), Board 3 and Board 5 (parabola, x₁<0<x₂).
- `q`: Board 2, humped curve and data plot. `c`: endpoint of `[c,d]`, input of the machine, and spoken name of the curve `C`.
- `K` is printed as a capital here; the transcript prints "k1". Gross's handwritten letter does not distinguish them.

**Photos versus video**:

- Invisible or illegible in the photos, read from the video: every item marked [dark], notably `x`, `2x−7`, `y`, `(y+7)/2`, `f⁻¹ machine`; the extra cross in B and the first `g=f⁻¹`; `p`, `q`, `f is not onto`, `f is not 1-1`, `x₁`, `x₂`; `C₁ C₂ C₃` on the S-curve; `x=f⁻¹(y)`, `x=log y`; `(x)`, `(y)`, `y=f⁻¹(x)`, `y=(x+7)/2`; `OP`, `OQ`, `PQ`; the curve `K₂` (only its white hatch marks remain in the photo), `K₂⁻¹` and `y=x`.
- Board 2: the photo shows only five of the six data crosses; the one at ≈(5.1, 5.1) is missing. The label `y=f(x)` of the broken curve is missing too, apart from a stray dash. The video is followed.
- Board 6: the photo shows `K₁ = y=x²`, the video a colon, `K₁: y=x²`. The handwriting on this photo looks retouched. The colon is followed.
- Board 5: the hatch marks on `K₁` and `K₂` are in the photo; no sampled frame shows them being drawn, and at V:2110 they are not there yet. When and why they were added is **not established**.
- Boards 1, 3 and 5 show a small rectangle at the bottom edge. It is on the board frame, not mathematical content. Isolated specks in the photos are ignored.
- **Still illegible**: nothing essential. The exact style (dashed or solid) of some [dark] lines is uncertain at 464×352.

**Slips by Gross** (kept as spoken; do not illustrate them literally):

- T:L128: "f is not defined on all of b". It is the *inverse* that would not be defined on all of B; he restates it in the next sentence.
- T:L176: "this number p, which is in our image between c and d". p is in the *range* `[c,d]` but, precisely, not in the image. Same looseness at T:L174 ("The image is from c to d") and T:L156 (second set "called the image").
- T:L185: "map into q under y", meaning under f.
- T:L210–212: "why do we minimize single-valued functions", self-corrected at once ("I'm sorry").
- T:L224–226: "a function which is not single-valued, if we take the points at which horizontal tangents occur". The graph is single-valued; he means **not 1:1**.
- T:L232: "infinitely many *functions* whose sine is equal to 1/2". He means *angles*.
- T:L237–238: "a function which is not single-valued, the inverse will be a multi-valued function". Again he means **not 1:1**.
- T:L285: "I simply fold this, rotate this thing". Self-corrected: the first step is the rotation.
- T:L336: "invertible, meaning that f is always rising". Always falling also works, as he said at T:L192.
- T:L355: "x1, y1 belongs to y1 equals f of x1". It matches the subscripts he has just added to `C₁`'s equation, which strictly remains `y=f(x)`.
- T:L388–390: "a function which is not single-valued… y equals x squared". `y=x²` is single-valued; he means **not 1:1**.
- T:L377 and Board 5: `y=√x=±√x` is written as an equality before he explains the convention. It is a statement of the problem, not a valid identity.
- T:L441: "for this particular curve, x and y are both positive". The curve meant is `K₁⁻¹` (vertical arrow, V:2348) and "over here" is `K₂` (hand on K₂, V:2352). The origin is ignored.

**Mathematical points to handle with care** (not raised by Gross):

- `K₁` contains the origin (`x≥0`) but `K₂` does not (`x<0`). Hence `K₂⁻¹` is `y=−√x` with x>0, strictly without the origin, although the drawn curves all start at O. The same holds for `C₁` and `C₂`.
- In sequences 14 and 15 the pieces share their cut points; Gross does not discuss it.

**Transcript issues**:

- T:L26: "What do we that subtraction is"; the audio has "What do we **mean** that subtraction is" (112 s).
- T:L128–129: "the domain of f, the domain of the inverse function": a false start. Whisper keeps only the corrected form.
- T:L207: "rising or following" should be "falling" (whisper: "falling", 1055 s).
- T:L169: "from to c to d", a typing error for "from c to d".
- T:L275: "switch the role" (whisper: "roll").
- `subtitles.srt` follows the official transcript, so it carries the errors of T:L26, T:L169 and T:L207.
- Whisper errors, irrelevant to timing: "the click, really" (clerk rarely, 132 s), "plus 7 equals 2 / over 2" (plus 7 over 2, 487 s), "alab experiment" (1010 s), "sign" for "sine" (1198, 2146 s), "styled" (started, 2059 s), "you're here for me" (you hear from me, 2227 s). It also drops repeated phrases: "Solve for x in terms of y" (gap 325.58–328.64 s) and "if you couldn't see these labels" (T:L155). No hallucinated segment was found in the credits.

**Method limitation**: the video was sampled, not watched continuously. Times marked V: are those of frames where an item is visible; a mark may have been made a few seconds earlier. Sequence starts come only from timestamps.json.

## 6. One-paragraph synthesis

Lecture 3 presents the inverse function as a "switch in emphasis": a function and its inverse "give us two different ways of expressing the same information". Elementary pairs (`2+3=5` and `5−3=2`, logarithm and exponential, sine and inverse sine) lead to `y=f(x)`, `x=f⁻¹(y)`, and to the example `y=2x−7`, `x=(y+7)/2`, where each machine undoes the other and both compositions give the identity. Existence is then settled, first with circles and arrows, then with graphs: f must be 1:1 and onto, which for an unbroken curve on an interval means always rising or always falling. The central difficulty is one of presentation. The equation `x=f⁻¹(y)` describes the very same curve as `y=f(x)`; the picture changes only if one insists that the input axis be horizontal (rotate 90°, flip) and be called x (rename), which produces `y=f⁻¹(x)`, the mirror image of `y=f(x)` in the line `y=x`. Finally, when a function is not 1:1, as with `x²` or `sin x`, one cuts it into 1:1 pieces, chooses one by an explicit convention (principal values), and takes care to match each piece with its own inverse. The announced risk is "misinterpretation versus non-comprehension": not failing to understand, but believing one has understood while using the wrong piece.
