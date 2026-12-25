# Pedagogical Analysis — Lecture 2 "Functions"

## 1. Metadata

- **Source**: MIT OCW, *MITRES18_006F10*, sequence 26_0102 (Herbert Gross, *Calculus Revisited*, lecture 2). The lecture has no spoken title. Gross opens with "our lesson today concerns functions" (T:L9), and Board 1 is headed `Functions:`.
- **Professor**: Herbert Gross ("HERBERT GROSS:" in the transcript). The title card at about 35–41 s reads "Herbert I. Gross, Senior Lecturer, Center for Advanced Engineering Study".
- **Video duration**: 2382.36 s (39:42), measured with ffprobe on `source/MITRES18_006F10_26_0102_300k.mp4`.
- **Opening credits**: the OCW announcer speaks from 0.00 to 19.10 s. MIT CAES title cards with music follow ("Center for Advanced Engineering Study", then "Herbert I. Gross") until the fade to the professor at about 41–41.5 s. **The lecture speech starts at 42.38 s** ("Hi.").
- **Speech end**: **the lecture speech ends at 2358.98 s** ("But until next time, goodbye."). **The closing credits start at 2361.98 s** (announcer: "Funding for the publication of this video…", the Rosenbaum Foundation card, then the MIT OCW donate card) and run to the end of the file.
- **Files used**:
  - `work/transcript.txt`, cleaned from `source/lecture2-transcript.pdf`. This transcript has no § numbering, so references are written **T:Lnn**, the line numbers in transcript.txt.
  - `work/timestamps.json`: 765 faster-whisper segments. All start times below come from it.
  - **Board 1** = `work/boards/tableau1.png` (= `source/tableau1.png`, 876×467).
  - **Board 2** = `work/boards/tableau2.png` (= `source/tableau2.png`, 887×462).
  - **Boards 3–6** = `source/tableaux3456.pdf`, checked directly. It has **only one page** (pdfinfo: `Pages: 1`, one embedded 1724×1352 JPEG). That page is a 2×2 photo sheet holding all four boards, so `work/boards/board3-1.png` is complete and nothing is missing. Each quadrant was cropped and enlarged for reading. The sheet is not laid out in lecture order, so boards are numbered by when they are used:
    - **Board 3** = top-left: "Intervals" / "Neighborhood of x=c"
    - **Board 4** = bottom-left: "Deleted Neighborhoods" / "Absolute Value"
    - **Board 5** = top-right: "Arithmetic of (Real) Functions" / "Sums, Products, etc of functions"
    - **Board 6** = bottom-right: "Composition of functions"
  - Video: only single frames were sampled, to check the credit boundaries. It was not watched frame by frame. Start times come from the timestamps of discourse markers.

## 2. Pedagogical sequence

Times are the `start` of the first faster-whisper segment of each sequence, in seconds.

| # | Start (s) | Sequence | Board |
|---|---|---|---|
| 1 | 42.38 | Introduction: functions as where calculus "should usually begin" | none |
| 2 | 91.80 | Set-theoretic definition of a function `f: A→B` | 1 (left) |
| 3 | 146.06 | Caveat: no element sent to two images (well-definedness) | 1 (left, diagram) |
| 4 | 190.26 | What the definition does *not* require: B need not be used up; many-to-one allowed | 1 (left, diagram) |
| 5 | 244.88 | Domain and range | 1 (left, bottom) |
| 6 | 304.74 | Image `C = f(A)`; notation `f(a)=b` | 1 (left, bottom) |
| 7 | 398.12 | Onto functions: Range = Image | 1 (right) |
| 8 | 438.44 | Worked example `A={1,2,3}`, `f(a)=4a`, `B={4,8,12}`; onto vs "into" | 1 (right) |
| 9 | 592.24 | One-to-one functions | 2 (left, top) |
| 10 | 734.22 | 1:1 and onto vs 1:1 but not onto | 2 (left, both diagrams) |
| 11 | 775.46 | Inverse function by "reversing the arrowheads"; why it fails without 1:1 and onto | spoken only |
| 12 | 875.40 | Transition to real variables: `s = 16t²` refined to a piecewise function | 2 (right, top) |
| 13 | 999.40 | Graph of the refined `s`; 1:1 while falling, not 1:1 after impact | 2 (right, graph) |
| 14 | 1068.32 | Motivation: physical experiments have interval domains | none (oral) |
| 15 | 1108.00 | Intervals: open, closed, half-open | 3 (left, top) |
| 16 | 1237.20 | Membership: `½∈(0,1)`, `0∉(0,1)`, `0∈[0,1]` | 3 (left, bottom) |
| 17 | 1292.30 | Neighborhood of `x=c`: open interval with c "inside" | 3 (right, top) |
| 18 | 1388.46 | Symmetric neighborhood `(c−h, c+h)`; asymmetry under `y=f(x)` | 3 (right, graph) |
| 19 | 1487.06 | Deleted neighborhood motivated by 0/0: `f(x) = (x²−9)/(x−3)` | 4 (left, top) |
| 20 | 1575.28 | Nearness of numbers → distance between `x₁` and `x₂` | 4 (left, bottom) |
| 21 | 1644.66 | Absolute value: analytic definition `|x₁−x₂| = +√(x₁−x₂)²` | 4 (right, top) |
| 22 | 1692.64 | Example `|x−3|<2` solved geometrically | 4 (right) |
| 23 | 1724.00 | Same example solved algebraically, then recap "picture vs analytic definition" | 4 (right, bottom) |
| 24 | 1822.52 | Arithmetic of functions: equality `f=g` | 5 (left) |
| 25 | 1915.90 | Sum and product of functions | 5 (right) |
| 26 | 2037.94 | Composition `q = g∘f` as chained machines | 6 (left) |
| 27 | 2180.18 | Order matters: `p = f∘g ≠ q = g∘f` | 6 (left bottom, right top) |
| 28 | 2288.30 | Conclusion: `fg`, `f∘g`, `g∘f` are all different | 6 (right, brace) |
| 29 | 2331.22 | Closing | none |

Detail:

1. **Introduction** (42.38 s). *Motivation.*
   - "this is perhaps where a course in calculus should usually begin" (T:L9–10). A function is a "relationship between certain variables".
   - Plan: begin in the "language of sets" from the supplementary notes, then specialize to "functions of a real variable for the remainder of the lecture" (T:L13–17).
   - Spoken only.

2. **Definition of a function** (91.80 s). *Definition.*
   - "f is a function from A to B means that f is a rule, which assigns to each element in set A, an element in set B" (T:L19–21).
   - Sets are pictured as circles with arrows labeled f: "This element is mapped into this element by f" (T:L22–26).
   - Board 1 (left): `f: A→B means that f is a rule which assigns to each a∈A an element b∈B`, with `rule` and `each` underlined, and a two-circle diagram `A —f→ B`.

3. **Caveat: well-definedness** (146.06 s). *Counter-example.*
   - "not to read more into a definition than what's already there… We will not say… let f send this element into this one and this one. This becomes non well-defined. It becomes ambiguous" (T:L28–34).
   - Board 1 diagram: the forbidden one-to-two arrow is **not legible**. There are darker, apparently erased strokes inside B (see §5).

4. **What the definition allows** (190.26 s). *Clarification.*
   - Two consequences: (i) "we do not insist that all of B be used up", meaning "surplus B's" (T:L36–39); (ii) "we do not prohibit one B from being the image of two different elements in A" (T:L39–43).
   - Board 1 diagram: an isolated `x` on the right of B (the surplus element), and two arrows from A meeting on one circled element of B (many-to-one).

5. **Domain and range** (244.88 s). *Definition.*
   - "the set A itself and that's called the domain of f" (T:L46).
   - Abbreviations: "D-O-M with an f or D-O-M with a subscript. Or a capital D with a subscript f" (T:L48–49).
   - "B… is called the range of f" (T:L51–52).
   - Board 1: `A= domain of f`, with `dom f` underneath, and `B= range of f`.

6. **Image** (304.74 s). *Definition.*
   - "let me just circle this. Let me call this the set C… It's called the image of f… Image is the part that's actually used up by f" (T:L55–61).
   - Notation: "the same f… and then a capital A in parentheses… the set of all things of the form f of x where x is in A" (T:L61–63).
   - For a single element: "we often write that as f of a equals b" (T:L66–67).
   - Board 1: `C= Image of f = f(A)`, plus `a —f→ b` and `f(a)=b`. The diagram labels `a` (in A) and `b` (in B).

7. **Onto** (398.12 s). *Definition.*
   - The text makes no distinction between image and range (T:L69–71).
   - "the function from A to B is said to be onto if its image equals its range" (T:L72–73).
   - Board 1 (right): `Onto Functions` (`Onto` underlined), `Range = Image`.

8. **Onto example** (438.44 s). *Worked example.*
   - "I picked A to be the set consisting of the numbers 1, 2, and 3"; "let f of a be 4a for each a in set capital A" (T:L78–81).
   - Computes `f(1)=4`, `f(2)=8`, `f(3)=12`, then "Let me now invent a new set B… 4, 8, and 12" (T:L85–87).
   - General point: if you start from A and take B as the set of images, "by default… B will be both the range and the image of f" (T:L95–98).
   - Ends at 571.74 s with the vocabulary: onto if "the entire range is used up", otherwise "simply called into, or not onto" (T:L100–103).
   - Board 1 (right): `Example:`, `→A={1,2,3}`, `f(a)=4a, a∈A`, `f(1)=4, f(2)=8`, `f(3)=12`, `B={4,8,12}`, `f: A→B`, and a diagram `1→4`, `2→8`, `3→12` between circles `A` and `B`.
   - The word "into" is **not on the board**.

9. **One-to-one** (592.24 s). *Definition.*
   - A feature "in no way… connected with onto" (T:L105–106).
   - Two possibilities: distinct elements have distinct images, or two distinct elements share an image (T:L111–116).
   - Motivation: when we study the image, a many-to-one map leaves "no way of knowing which of these two elements we're talking about" (T:L118–123).
   - Reading of the board formula: "If a1 and a2 have the same image, then they must be the same element" (T:L125–126).
   - Board 2 (left): `One-to-One Functions`, `f(a₁)=f(a₂) —?→ a₁=a₂` (`f(a₁)` and `f(a₂)` underlined, `?` over the arrow), and a diagram with `a₁`, `a₂` in A mapped to `f(a₁)`, `f(a₂)` in B.

10. **1:1 and onto vs 1:1 not onto** (734.22 s). *Example + counter-example.*
    - "I've drawn this picture so that my function f is both 1:1… And secondly, it also happened to be onto" (T:L132–134).
    - "if I do this notice now that the function from A to B is still 1:1… But now… the function is no longer onto" (T:L136–139).
    - Board 2 (left, lower diagram): `A —f→ B`, three arrows, and two circled `○` elements in B that are not hit. This looks like the "after" state, with the extra elements added.

11. **Inverse function** (775.46 s). *Definition + counter-example.*
    - "if a function happens to be both 1:1 and onto… we can induce a new function, which I'll call g from B to A by essentially reversing the arrowheads… This function is called the inverse function" (T:L141–145).
    - Failure cases, from 810.12 s:
      - If f is not onto, "g doesn't act on those at all" (the uncovered elements of B) (T:L152–155).
      - If f is not 1:1, "the element here in B is assigned to two different elements in A" (T:L157–160).
    - **On no board**: there is no `g: B→A`, no reversed arrows, and no "inverse".

12. **Back to `s = 16t²`** (875.40 s; the formula is named at 900.82 s). *Transition + refinement of a known example.*
    - "that particular part of our course has nothing to do with real variables" (T:L162–163). "let's go back to our old friend… s equals 16t squared" (T:L165–166).
    - Physical setting: no air resistance, object released, distance in feet after t seconds (T:L170–172).
    - The formula holds "only when t is between 0 and t sub g". After that the distance stays "16t sub g squared" (T:L178–183).
    - Board 2 (right): heading `Functions of a Real Variable`, `s = 16t²`, a small sketch of a dropped object above a ground line labeled `t_G`, and the piecewise definition `s = { 0, t<0 ; 16t², 0≤t≤t_G ; 16t_G², t>t_G }`.

13. **Graph and the 1:1 aside** (999.40 s). *Geometric interpretation.*
    - "The graph is not this… The distance is 0 until t equals 0. Then the distance… increases up till the time the object hits the ground. And then it levels off" (T:L184–187).
    - Aside: in the falling strip "two different times cannot yield the same distance", so the function is 1:1 there ("let's call this t1 and t2"). After impact it is "no longer 1:1" (T:L187–195).
    - Board 2 (right): axes `s` and `t`; a curve that is 0, then rises, then goes flat; ticks `t₁ t₂` in the rising part and `t₃ t₄` in the flat part, with projection lines.
    - The rejected graph ("not this") is **not visible**, and `t₃`, `t₄` are **never spoken** (see §5).

14. **Why interval domains** (1068.32 s). *Motivation.*
    - "In most cases, when we do a physical experiment it's over some time interval… let's measure it for one hour. Or… until 3 o'clock tomorrow".
    - "our domain happens to be a connected interval, whatever that means intuitively" (T:L198–203).
    - Spoken only.

15. **Intervals** (1108.00 s). *Definition.*
    - Open interval: "the set of all x which greater than a and less than b… It's written this way with parentheses" (T:L206–208).
    - Closed interval: the same, "inclusively" (T:L208–210).
    - "pictorially, you can't tell these apart… since a point has no thickness" (T:L210–217).
    - Half-open/half-closed interval, from 1187.12 s (T:L219–222).
    - Rationale, from 1209.10 s: "this is all notation… why we concentrate so heavily on… intervals". The input "is usually defined on some continuous interval" (T:L222–229).
    - Board 3 (left): `Intervals`, `{x: a<x<b} = (a,b)`, `{x: a≤x≤b} = [a,b]`, a number line marked `a`, `b`, and `{x: a≤x<b} = [a,b)`.

16. **Membership in intervals** (1237.20 s). *Worked example (analytic vs geometric).*
    - "1/2 being in the open interval from 0 to 1 does not need a picture… On the other hand, by use of a picture… rather easy to visualize" (T:L231–235).
    - "0 does not belong to the open interval from 0 to 1, but it does belong… to the closed interval" (T:L237–241). This is the "point versus dot" subtlety.
    - Board 3 (left): `½ ∈ (0,1)`, `0 < ½ < 1`, a number line `0 ½ 1`, `0 ∉ (0,1)`, `0 ∈ [0,1]`.

17. **Neighborhood** (1292.30 s). *Definition.*
    - "A neighborhood of a point c, a neighborhood of x equal c is simply an interval which contains c inside" (T:L245–246).
    - Why open, from 1330.50 s: "I've drawn this as an open interval… We do not want the situation where c is one of the endpoints", because "we will want to study what's happening just before… and just after" (T:L252–261).
    - Board 3 (right): `Neighborhood of x=c`, `(open) Interval which contains c "inside"` ("open" in parentheses, looks added later), and a small number line with `c` between two endpoints.
    - The labels on that small number line are **only partly legible**.

18. **Symmetric neighborhood** (1388.46 s). *Definition + geometric caveat.*
    - "if c is in the middle… that's called a symmetric neighborhood… You write down c minus h to c plus h" (T:L263–268).
    - Asymmetry: "I've marked off equal intervals on both sides of l. But… they do not project onto equal intervals on either side of c". The fix is to "take the smaller of these two widths" (T:L271–278).
    - Recap of the purpose of neighborhoods at 1472.50 s (T:L280–282).
    - Board 3 (right): `Symmetric (c−h, c+h) Neighborhood`, and a graph with axes `y`, `x`, the curve `y=f(x)`, lines at `L+h`, `L`, `L−h` on the y-axis, and a bracketed interval around `c` on the x-axis.

19. **Deleted neighborhood** (1487.06 s). *Definition motivated by an example.*
    - "deleted neighborhood. And that in turn, is very strongly connected with 0/0" (T:L284–285).
    - `f(x) = (x²−9)/(x−3)`: at x=3 the output is "9 minus 9 over 3 minus 3, or 0/0" (T:L287–288).
    - For x≠3 "we can cancel x minus 3 from numerator and denominator… let's just delete that point. And that's called a deleted neighborhood" (T:L293–300).
    - Board 4 (left): `Deleted Neighborhoods`, `f(x) = (x²−9)/(x−3)`, `f(3) = 0/0`, a number line bracketing `3`, and `f(x) = (x+3)(x−3)/(x−3)` with the `(x−3)` factors struck through.

20. **Distance between numbers** (1575.28 s; "Do you really talk about the distance between numbers?" at 1589.90 s). *Motivation, geometric → analytic.*
    - "is 7 near 3?… you certainly don't mean close to in the geometric sense. You mean the difference between them is small" (T:L304–308).
    - "if you're going this way, it's just… x2 minus x1… the other way… x1 minus x2… the distance… is just the magnitude of the difference" (T:L312–315).
    - Board 4 (left, bottom): `"distance"(x₁,x₂) = { x₂−x₁ ; x₁−x₂ }` and a number line with `x₁`, `x₂` and arrows both ways.

21. **Absolute value** (1644.66 s; the definition proper at 1658.64 s). *Definition.*
    - "the concept of absolute value. Perhaps one of the most critical analytical geometric topics" (T:L316–317).
    - "the absolute value of x1 minus x2 to be the positive square root of x1 minus x2 squared". Squaring and taking the positive root only "changed the sign" when the quantity is negative (T:L319–324).
    - Board 4 (right): `Absolute Value`, `|x₁−x₂| = +√(x₁−x₂)²`.

22. **Example `|x−3|<2`, geometric** (1692.64 s). *Worked example.*
    - "Geometrically what it says is that x is within two units of 3… draw in 3, mark off two units on either side" (T:L327–331).
    - Board 4 (right): `|x−3| < 2`, a hatched number line `1 3 5`, and `1 < x < 5` underlined.

23. **Same example, algebraic, then recap** (1724.00 s; recap at 1798.98 s). *Derivation.*
    - "the positive square root of x minus 3 squared is less than 2. So I will square both sides… x squared minus 6x plus 9 minus 4… Plus 5 is less than 0. This factors into x minus 1 times x minus 5" (T:L333–337).
    - Sign argument: the factors have opposite signs and x−5 is the smaller, so x−1>0 and x−5<0 (T:L337–341).
    - Recap: "when you can draw the picture, it's worth a thousand words. If you can't draw the picture or you're suspicious about the picture, especially when it involves point versus dot… resort to the analytic definition. These do not replace one another, they work hand in hand" (T:L347–350).
    - Board 4 (right, bottom): `+√(x−3)² < 2`, `(x−3)² < 4`, `x²−6x+5 < 0`, `(x−1)(x−5) < 0` with `>0` under `(x−1)` and `<0` under `(x−5)`, then `} 1 < x < 5` underlined.
    - The recap is spoken only.

24. **Equality of functions** (1822.52 s). *Definition + counter-example.*
    - "Can we combine functions to form functions?" (T:L352).
    - Two functions are equal if "they're defined on the same domain" and "for each input… each function gives you the same output" (T:L356–358).
    - Example, from 1855.62 s: A = B = {0,1}, `f: 0→0, 1→1`, `g: 0→1, 1→0`. They have the same domain and the same image, but "f and g do different things to 0… equality means I can't tell f from g" (T:L358–367).
    - Board 5 (left): `Arithmetic of (Real) Functions`, `f=g means 1. dom f = dom g (=A) 2. f(x)=g(x), all x∈A`, `Example: A={0,1}, B={0,1}`, a diagram A→B labeled `f`, and tables `f: 0→0, 1→1` and `g: 0→1, 1→0`.

25. **Sum and product** (1915.90 s). *Definition by example.*
    - "Can I add… multiply… subtract two functions?… yes in a rather simple way" (T:L369–371).
    - `f(x)=2x` (f(1)=2, f(2)=4, f(3)=6) and `g(x)=x+1` (g(1)=2, g(2)=3, g(3)=4) (T:L374–378).
    - Sum: "h of x is 3x plus 1" (T:L381). Product: "2x times x plus 1… 2x squared plus 2x" (T:L383–385).
    - From 1986.02 s, the picture for the sum: 1→4, 2→7, 3→10 (T:L388–390).
    - Justification: the outputs are real numbers, so they can be added and multiplied (T:L392–394).
    - Board 5 (right): `Sums, Products, etc of functions`, `A={1,2,3}`, `f(x)=2x, x∈A`, `g(x)=x+1, x∈A`, `h(x)=f(x)+g(x) = 2x+(x+1) = 3x+1`, `K(x)=f(x)g(x) = 2x²+2x`, and a diagram `A —h→ B` with `1→4`, `2→7`, `3→10`.

26. **Composition `q = g∘f`** (2037.94 s; "It's called composition of functions" at 2053.62 s). *Definition by example (machine model).*
    - "We run x through the f machine, the output will be 2x. Now we run the output of the f machine into the g machine… the output will be 2x plus 1" (T:L401–407).
    - "these two together can be thought of as being one function machine, which I'll call the q machine" (T:L409–412).
    - Motivation: "the first variable is related to the second… the second… to the third… relate the first variable to the third" (T:L413–416).
    - Notation, from 2132.48 s: "This is not an O… it's a little circle… It's not gof. It's g circle f" (T:L418–419); "apply f to x and then apply g to the result" (T:L422–423).
    - Domain, from 2163.50 s: "the domain of the q machine is the same as the domain of f" (T:L424–426).
    - Board 6 (left): `Composition of functions`, a box diagram `x → [f-machine] —2x→ [g-machine] → 2x+1` inside an outer box, `q = g∘f → q(x) = g(f(x))` (`g(f(x))` underlined), `f(x)=2x, g(x)=x+1`, `q(x)=2x+1`, and `dom q = dom f` underlined with a wavy line.

27. **Order matters** (2180.18 s). *Counter-example / analogy.*
    - "when you add two numbers… it makes no difference… when you divide two numbers… the quotient does depend on the order" (T:L429–432).
    - "Let's call p the function which starts with the g machine followed by the f machine", followed by the "fog" joke (T:L432–435).
    - g outputs x+1, then "f doubles the input… Twice x plus 1… 2x plus 2" (T:L439–444), compared with q(x)=2x+1 (T:L446–449).
    - Board 6: `a+b = b+a` and `a÷b ≠ b÷a` (left, bottom). On the right, `p = f∘g`, the diagram `x → [g] —x+1→ [f] → 2(x+1)`, `p(x) = 2(x+1) = 2x+2`, and `q(x) = 2x+1`.

28. **Conclusion on composition** (2288.30 s). *Recap.*
    - Composition is "the most important new concept"; "It's the one that occurs all the time in related rates problems".
    - (1) "what you get depends on the order"; (2) "neither of these is the same as this. That combining two functions is not the same as multiplying the outputs" (T:L449–456).
    - Board 6 (right, bottom): a brace grouping `f(x)g(x) = 2x(x+1)`, `f∘g(x) = 2x+2`, `g∘f(x) = 2x+1`.

29. **Closing** (2331.22 s). *Recap.*
    - "Our main aim today was to introduce functions, the language that we're going to be using the rest of the way… Starting next time… more specific calculus contexts. But until next time, goodbye" (T:L458–462).
    - Spoken only. Speech ends at 2358.98 s.

## 3. Mathematical objects manipulated

| Object | Symbolic form (board) | Board | Role / transformation |
|---|---|---|---|
| Function (definition) | `f: A→B means that f is a rule which assigns to each a∈A an element b∈B` | 1 | Set-theoretic definition; arrow diagram between two circles |
| Domain | `A= domain of f`, `dom f` | 1 | Named; spoken alternatives `D_f`, `dom_f` not written |
| Range | `B= range of f` | 1 | Named |
| Image | `C= Image of f = f(A)` | 1 | Part of B actually hit; spoken as "the set of all f(x), x in A" |
| Element mapping | `a —f→ b`, `f(a)=b` | 1 | Notation for one assignment |
| Onto | `Onto Functions`, `Range = Image` | 1 | Definition |
| Onto example | `A={1,2,3}`, `f(a)=4a, a∈A`, `f(1)=4, f(2)=8`, `f(3)=12`, `B={4,8,12}`, `f: A→B` | 1 | B is built as the set of images, so f is automatically onto |
| One-to-one | `f(a₁)=f(a₂) —?→ a₁=a₂` | 2 | Definition as an implication; diagrams for 1:1 onto and 1:1 not onto |
| Inverse function | none (spoken: "g from B to A") | none | Built by reversing the arrows; exists only if f is 1:1 and onto |
| Falling body, refined | `s = 16t²`; `s = {0, t<0; 16t², 0≤t≤t_G; 16t_G², t>t_G}` | 2 | Piecewise refinement of the "old friend"; impact time `t_G` |
| Graph of s | axes `s`, `t`; ticks `t₁ t₂` (rising part), `t₃ t₄` (flat part) | 2 | 1:1 while falling, not 1:1 after impact |
| Open interval | `{x: a<x<b} = (a,b)` | 3 | Definition |
| Closed interval | `{x: a≤x≤b} = [a,b]` | 3 | Definition |
| Half-open interval | `{x: a≤x<b} = [a,b)` | 3 | Definition |
| Interval membership | `½ ∈ (0,1)`, `0 < ½ < 1`, `0 ∉ (0,1)`, `0 ∈ [0,1]` | 3 | Analytic test vs number-line picture |
| Neighborhood | `Neighborhood of x=c`: `(open) Interval which contains c "inside"` | 3 | Definition; c must be interior |
| Symmetric neighborhood | `(c−h, c+h)` | 3 | c in the middle; the graph `y=f(x)` with `L+h, L, L−h` shows symmetry is lost under f |
| Function with a 0/0 point | `f(x) = (x²−9)/(x−3)`, `f(3) = 0/0`, `f(x) = (x+3)(x−3)/(x−3)` | 4 | Factor and cancel for x≠3; motivates deleting 3 |
| Distance | `"distance"(x₁,x₂) = { x₂−x₁ ; x₁−x₂ }` | 4 | Directed differences; distance is their magnitude |
| Absolute value | `|x₁−x₂| = +√(x₁−x₂)²` | 4 | Analytic definition |
| Inequality example | `|x−3| < 2` → `+√(x−3)² < 2` → `(x−3)² < 4` → `x²−6x+5 < 0` → `(x−1)(x−5) < 0` (`>0`, `<0`) → `1 < x < 5` | 4 | Solved geometrically (number line `1 3 5`) and algebraically (square, expand, factor, signs) |
| Equality of functions | `f=g means 1. dom f = dom g (=A) 2. f(x)=g(x), all x∈A` | 5 | Definition |
| Non-equal pair | `A={0,1}, B={0,1}`; `f: 0→0, 1→1`; `g: 0→1, 1→0` | 5 | Same domain and same image, yet f≠g |
| Sum of functions | `h(x)=f(x)+g(x) = 2x+(x+1) = 3x+1`; diagram `1→4, 2→7, 3→10` | 5 | Pointwise sum on `A={1,2,3}` with `f(x)=2x`, `g(x)=x+1` |
| Product of functions | `K(x)=f(x)g(x) = 2x²+2x` | 5 | Pointwise product; the name `K` is not spoken |
| Composition q | `q = g∘f → q(x) = g(f(x))`; `x → [f-machine] —2x→ [g-machine] → 2x+1`; `q(x)=2x+1` | 6 | Chained machines; `dom q = dom f` |
| Commutativity analogy | `a+b = b+a`, `a÷b ≠ b÷a` | 6 | Arithmetic analogy for order dependence |
| Composition p | `p = f∘g`; `x → [g] —x+1→ [f] → 2(x+1)`; `p(x) = 2(x+1) = 2x+2` | 6 | Reversing the order gives a different function |
| Final comparison | `f(x)g(x) = 2x(x+1)`, `f∘g(x) = 2x+2`, `g∘f(x) = 2x+1` | 6 | The product differs from both compositions, which differ from each other |

## 4. Concepts explained

- **Function as a rule between sets (set-theoretic definition)**
  - A function from A to B is "a rule, which assigns to each element in set A, an element in set B" (T:L20–21). *rule* and *each* are underlined on Board 1.
  - The definition is read literally. You may not add requirements (that all of B is used, or that images are distinct), and you may not drop any (each a gets exactly one image).
  - Geometric framing: circles and arrows ("notice the geometric wording again… mapped into", T:L24).
  - *Anchor*: T:L19–43, Board 1.

- **Well-definedness (single-valuedness)**
  - One element may not be sent to two elements, because that would force "the value judgment as to which of two things" it maps into (T:L32–34).
  - The full reason is postponed ("we'll mention as our course proceeds").
  - *Anchor*: T:L28–34, Board 1 diagram (forbidden arrow not legible).

- **Domain, range, image**
  - Domain: the set f acts on. Range: the target set B. Image `f(A)`: "the part that's actually used up".
  - Why the image is introduced: a surplus element makes B a worse description than C of "what f does to A" (T:L54–61).
  - *Anchor*: T:L45–64, Board 1.

- **Onto vs "into"**
  - f is onto when image = range.
  - Whenever B is defined as the set of images of a formula on A, f is onto "by default". This is why the text does not distinguish range from image (T:L95–99).
  - Otherwise f is "into, or not onto" (T:L102).
  - *Anchor*: T:L69–103, Board 1 (right).

- **One-to-one (1:1)**
  - Independent of onto. Distinct inputs have distinct images, written as the implication `f(a₁)=f(a₂) → a₁=a₂`.
  - Motivation: when studying a function through its image, a many-to-one map hides which input produced a given output (T:L118–123).
  - *Anchor*: T:L105–139, Board 2 (left).

- **Inverse function by "reversing the arrowheads"**
  - If f is both 1:1 and onto, reversing the arrows defines `g: B→A`, the inverse.
  - Not onto: g is not defined on all of B. Not 1:1: g would give one element two images, which breaks single-valuedness.
  - Announced as playing "a very important role" later (T:L145).
  - *Anchor*: T:L141–160. **No board.**

- **Refining a physical model to a piecewise function**
  - `s = 16t²` holds only while the object falls. The full function is 0 before release, `16t²` on `0≤t≤t_G`, and the constant `16t_G²` after impact.
  - The graph rises, then "levels off". It is 1:1 on the falling strip and not 1:1 after impact.
  - This ties the abstract 1:1 idea back to a real-variable example.
  - *Anchor*: T:L162–195, Board 2 (right).

- **Intervals as the natural domains of real-variable functions**
  - Experiments run "over some time interval", so domains are usually "connected interval[s]" (T:L198–203).
  - Open, closed and half-open intervals are defined as sets.
  - Analytic framing (set-builder) vs geometric framing (a stretch of the number line): "pictorially, you can't tell these apart… since a point has no thickness" (T:L210–217). The open/closed difference ("point versus dot") is where the picture becomes unreliable.
  - *Anchor*: T:L197–241, Board 3 (left).

- **Neighborhood (open interval containing c "inside")**
  - Chosen so that c is interior.
  - Reason: calculus will study "what's happening just before we get to a certain point and just after we leave that point". An endpoint leaves one side without information (T:L254–261).
  - *Anchor*: T:L243–261, Board 3 (right).

- **Symmetric neighborhood `(c−h, c+h)`**
  - Algebraically easier.
  - Geometric caveat: equal intervals around `L` on the y-axis do not project through `y=f(x)` onto equal intervals around `c` ("if this had been a straight line" they would).
  - Fix: shrink to the smaller width. "if the neighborhood is not symmetric, we can always make it symmetric" (T:L277).
  - This seems to prepare the ε–δ definition of limits. The professor does not say so, but the `L±h` notation around `y=f(x)` points that way.
  - *Anchor*: T:L263–282, Board 3 (right, graph).

- **Deleted neighborhood motivated by 0/0**
  - `f(x) = (x²−9)/(x−3)` gives 0/0 only at x=3.
  - In a neighborhood of 3 with 3 removed, cancelling `(x−3)` is legitimate ("Remember, we can't divide by 0"). So we study f near 3 without evaluating it at 3.
  - *Anchor*: T:L284–300, Board 4 (left).

- **Nearness → distance → absolute value (geometric-to-analytic translation)**
  - "close to" is geometric. Its arithmetic counterpart is "the difference between them is small".
  - Distance is the magnitude of the directed difference (`x₂−x₁` or `x₁−x₂`). It is defined analytically as `|x₁−x₂| = +√(x₁−x₂)²`: squaring and taking the positive root changes the sign only when the quantity is negative.
  - Called "perhaps one of the most critical analytical geometric topics" of the early course.
  - *Anchor*: T:L302–324, Board 4.

- **Picture and analytic definition "work hand in hand"**
  - For `|x−3|<2`, the picture gives `1<x<5` immediately.
  - The analytic route (square, expand to `x²−6x+5<0`, factor `(x−1)(x−5)<0`, sign analysis) reaches the same answer "even though it wasn't quite as comfortable".
  - Rule: use the picture when you can draw it. Use the analytic definition when you cannot, or when you are "suspicious about the picture, especially when it involves point versus dot" (T:L347–350).
  - This explicitly continues lecture 1's "picture is worth a thousand words" thesis.
  - *Anchor*: T:L327–350, Board 4 (right).

- **Equality of functions**
  - Same domain, and the same output for every input.
  - Having the same domain and the same image is not enough (the f, g example on {0,1}): "equality means I can't tell f from g" (T:L366–367).
  - *Anchor*: T:L355–367, Board 5 (left).

- **Pointwise arithmetic of functions**
  - Because the outputs are real numbers, sums and products are defined pointwise: `h = f+g`, `K = fg`.
  - Subtraction is mentioned orally only.
  - *Anchor*: T:L369–394, Board 5 (right).

- **Composition (machine model)**
  - The output of the f machine is fed into the g machine. The combined "q machine" is `q = g∘f`, `q(x) = g(f(x))`, with `dom q = dom f`.
  - Motivation: chains of related variables (1st→2nd→3rd) and "related rates problems".
  - Notation: the symbol is a small circle, not the letter O ("It's not gof. It's g circle f").
  - *Anchor*: T:L396–426 and T:L452, Board 6 (left).

- **Non-commutativity of composition, and how it differs from the product**
  - `f∘g` and `g∘f` generally differ (`2x+2` vs `2x+1`), just as `a÷b ≠ b÷a` while `a+b = b+a`.
  - "most importantly", composition is not the product of outputs (`f(x)g(x) = 2x(x+1)`).
  - *Anchor*: T:L428–456, Board 6 (right).

## 5. Cross-validation notes

**Spoken but not on any board** (flag for the animation):

- Seq. 1: the introduction (calculus "should usually begin" with functions; sets from the supplementary notes).
- Seq. 3: the forbidden one-to-two assignment ("let f send this element into this one and this one"). Board 1 has darker, smudged, apparently erased strokes near the circled element of B, but no legible one-to-two arrow survives.
- Seq. 5: the abbreviations "D-O-M with a subscript" and "capital D with a subscript f". Only `dom f` is written.
- Seq. 6: the circle drawn around set C inside B ("let me just circle this. Let me call this the set C"). Only a faint, possibly erased, curve is visible, and `C` appears only in the text `C= Image of f`. The spoken description of `f(A)` as "the set of all things of the form f of x where x is in A" is not written in set-builder form.
- Seq. 8: the term "into" (not onto).
- Seq. 9: the "same image" alternative (two elements of A sharing an image). It may be the darker second stroke from `a₂` toward `f(a₁)` in the upper Board 2 diagram, but that is not clearly legible.
- Seq. 11: **the entire inverse-function passage**: `g` from B to A, the reversed arrowheads, the word "inverse", and both failure cases.
- Seq. 12: the physical assumptions ("no air resistance", "feet after t seconds").
- Seq. 13: "The graph is not this". The rejected graph (presumably the full parabola) is not visible on Board 2; it was erased or only gestured at.
- Seq. 14: the time-interval motivation ("one hour", "until 3 o'clock tomorrow", "connected interval").
- Seq. 15: open vs closed endpoint marks. Gross says you cannot tell the intervals apart "unless we draw in the appropriate diagram". At this photo resolution the `a—b` number line on Board 3 shows no distinguishable open/closed marks.
- Seq. 17: the reasons for an *open* neighborhood (before/after the point).
- Seq. 18: the fix "take the smaller of these two widths" is not drawn as a separate construction. The straight line in "if this had been a straight line" is not drawn.
- Seq. 19: "as long as x is not equal to 3" is spoken but `x≠3` is not visible on Board 4. The simplified `f(x) = x+3` is not written as its own line; it is only implied by the cancellation strokes.
- Seq. 20: "is 7 near 3?".
- Seq. 23: the sign argument ("x minus 5 is less than x minus 1, this must be the smaller") appears on the board only as `>0` / `<0` under the factors. The intermediate `x²−6x+9−4` is spoken but the board goes straight to `x²−6x+5 < 0`. The closing maxim ("worth a thousand words… work hand in hand") is not written.
- Seq. 24: "They both have the same image". The Board 5 diagram shows only f's arrows (labeled `f`); g appears only as the table `0→1, 1→0`.
- Seq. 25: the values `f(1)=2, f(2)=4, f(3)=6` and `g(1)=2, g(2)=3, g(3)=4`, and the question about subtraction.
- Seq. 26: the "related rates" and "first/second/third variable" motivation.
- Seq. 27: the "fog" joke.
- Seq. 29: the closing recap.

**Written but not spoken, or spoken differently**:

- Board 5: the product is named `K(x)`. In speech it is unnamed ("If I multiply these together").
- Board 2: the ticks `t₃`, `t₄` in the flat part are never named aloud. Only "t1 and t2" are named; the post-impact pair is described as "any two values of t".
- Board 2: the heading `Functions of a Real Variable` is not read aloud. It corresponds to T:L164 ("zero in, on our specific calculus of a single variable course").
- Board 3: in `(open) Interval which contains c "inside"`, "open" is in parentheses and looks squeezed in. This fits the spoken afterthought at T:L252 ("you may notice I've drawn this as an open interval").
- Board 4: a stray **`37`** in the middle of the left half is not explained in the transcript. It may be a production or frame mark (lecture 1's analysis noted "37 min" on its Board 1). Flagged, not interpreted.
- Board 4: the heading `Deleted` looks overwritten or heavily marked (underlined, or possibly struck through). It still reads "Deleted Neighborhoods", which matches the speech.
- Board 3: the labels on the small neighborhood number line (`c`, and something like `h` or `b`) are **partly illegible**.

**Misspeakings and transcript issues**:

- T:L94: "the range of B and the image of B… happen to be the same". The meaning, consistent with Board 1 `Range = Image`, is the range and image *of f*.
- T:L209: "is called the closed set or the closed interval". "closed set" is a slip, corrected in the same breath.
- T:L389: "If A is 1, 3x plus 1 is 4. **2 times 3** plus 1 is 7". This should be 3 times 2 plus 1 (x=2). The result 7 is correct and matches Board 5 (`2→7`). "If A is 1" means "if x is 1".
- T:L306: "I would say here that 7 is very near to 3". Taken literally this contradicts the next sentence. It is probably a deliberate provocation ("it depends on context") or a mis-transcription. Ambiguous; left as is.
- T:L272: "both sides of l". Board 3 has capital `L` (`L+h, L, L−h`).
- T:L178: spoken "t sub g", written `t_G` (capital G). A notational difference only.
- Whisper vs official transcript: faster-whisper has "goth" (2141.38 s) and "a no" (2215.72 s) where the PDF has "gof" and "an O". It also has "close 2" (1604.80 s) for "close to" and "d-o-n" (269.54 s) for "D-O-M". The official transcript is followed for wording; timestamps.json is used only for timing.
- **Whisper hallucination during the credits**: three segments at 26.52–42.20 s ("The output will be time, and the output will be what? The square of the input multiplied by 16. Observe that from there, I do not have another.") are not in the official transcript. Frames at 22, 30 and 40 s show only the MIT CAES title cards with music, and the professor appears at about 41 s. Ignore these segments. **42.38 s ("Hi.") is the real start of the speech.**

**Method limitation**: the video was checked only at sampled frames, around the credit boundaries. Boards are matched to sequences by content, and start times come from the timestamps of discourse markers.

## 6. One-paragraph synthesis

Lecture 2 builds the vocabulary of functions that the rest of the course will "speak". It starts from an abstract set-theoretic definition, read literally: a rule assigning to *each* element of A *an* element of B. From that it derives domain, range and image, the independent properties onto and one-to-one, and the inverse function, which exists only when both hold. It then turns to functions of a real variable by refining the old friend `s = 16t²` into a piecewise function on its physically meaningful time interval. That refinement motivates the real-variable building blocks calculus will need: intervals (open, closed, half-open); neighborhoods with c strictly "inside"; symmetric neighborhoods `(c−h, c+h)`; deleted neighborhoods, motivated by the 0/0 of `(x²−9)/(x−3)` at 3; and absolute value as the analytic form of geometric "nearness", `|x₁−x₂| = +√(x₁−x₂)²`. The lecture ends with the arithmetic of functions: pointwise equality, sum and product, and composition. Composition is singled out as the genuinely new, non-intuitive operation, because `g∘f ≠ f∘g` and neither equals the product `fg`. Throughout, lecture 1's thesis is restated: the picture and the analytic definition "do not replace one another, they work hand in hand". The analytic definition decides whenever the picture cannot, as with "point versus dot".
