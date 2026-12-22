# Calculus I

## Limits

### Q: What does $\lim_{x \to a} f(x) = L$ mean, in plain words?
A: As $x$ gets arbitrarily close to $a$ (without needing to equal $a$), the values $f(x)$ get arbitrarily close to $L$. It describes the **approach**, not the value at $a$ itself.
Tags: limit, definition

### Q: Can $\lim_{x \to a} f(x)$ exist even if $f(a)$ is undefined? Give an example.
A: Yes. For $f(x) = \dfrac{x^2 - 1}{x - 1}$, $f(1)$ is undefined, but for $x \ne 1$, $f(x) = x + 1$, so $\lim_{x \to 1} f(x) = 2$. The limit only cares about nearby values.
Tags: limit, definition, trap

### Q: Can $\lim_{x \to a} f(x)$ differ from $f(a)$ when both exist?
A: Yes. If $f(x) = x + 1$ for $x \ne 1$ and $f(1) = 5$, then $\lim_{x \to 1} f(x) = 2$ but $f(1) = 5$. The graph has a hole at $(1, 2)$ and a stray point at $(1, 5)$. This is a removable discontinuity.
Tags: limit, continuity, trap

### Q: When does a two-sided limit exist, in terms of one-sided limits?
A: $\lim_{x \to a} f(x)$ exists (and equals $L$) exactly when **both** one-sided limits exist and agree: $\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = L$.
If the two sides approach different values, the two-sided limit does not exist (DNE).
Tags: limit, one-sided

### Q: Evaluate $\lim_{x \to 2} (3x^2 - x + 5)$.
A: Polynomials are continuous everywhere, so substitute directly: $3(4) - 2 + 5 = 15$.
Tags: limit, direct-substitution

### Q: Which functions allow direct substitution for limits?
A: Any function **continuous at the point**: polynomials, rational functions (where the denominator is nonzero), roots, exponentials, logarithms, sine and cosine — as long as $a$ is in the domain and no denominator vanishes there. Direct substitution is always the first thing to try.
Tags: limit, direct-substitution, continuity

### Q: Evaluate $\lim_{x \to 1} \dfrac{x^2 - 1}{x - 1}$.
A: Direct substitution gives $\dfrac{0}{0}$ (indeterminate — not an answer). Factor: $\dfrac{(x-1)(x+1)}{x-1} = x + 1$ for $x \ne 1$, so the limit is $1 + 1 = 2$.
Tags: limit, factoring, indeterminate

### Q: Evaluate $\lim_{x \to 3} \dfrac{x^2 - 9}{x - 3}$.
A: Factor the numerator: $\dfrac{(x-3)(x+3)}{x-3} = x + 3$ for $x \ne 3$, so the limit is $6$.
Tags: limit, factoring

### Q: What does the indeterminate form $\dfrac{0}{0}$ actually tell you?
A: Only that direct substitution failed and more work is needed. The limit might be any number, $\infty$, or might not exist — $\dfrac{0}{0}$ is a signal to factor, rationalize, or use another technique, never a final answer.
Tags: limit, indeterminate, trap

### Q: Evaluate $\lim_{x \to 0} \dfrac{\sqrt{x+4} - 2}{x}$.
A: Multiply top and bottom by the conjugate $\sqrt{x+4} + 2$:
$\dfrac{(x+4) - 4}{x(\sqrt{x+4}+2)} = \dfrac{x}{x(\sqrt{x+4}+2)} = \dfrac{1}{\sqrt{x+4}+2} \to \dfrac{1}{4}$.
Tags: limit, rationalizing, conjugate

### Q: State the two classic trig limits at $0$.
A: $\lim_{x \to 0} \dfrac{\sin x}{x} = 1$ and $\lim_{x \to 0} \dfrac{1 - \cos x}{x} = 0$.
Both require $x$ in **radians**. In degrees the first limit is $\dfrac{\pi}{180}$, not $1$.
Tags: limit, trig, trap

### Q: Evaluate $\lim_{x \to 0} \dfrac{\sin 3x}{x}$.
A: Rewrite as $3 \cdot \dfrac{\sin 3x}{3x}$. As $x \to 0$, also $3x \to 0$, so $\dfrac{\sin 3x}{3x} \to 1$ and the limit is $3$.
Tags: limit, trig

### Q: Evaluate $\lim_{x \to 0} \dfrac{\tan x}{x}$.
A: $\dfrac{\tan x}{x} = \dfrac{\sin x}{x} \cdot \dfrac{1}{\cos x} \to 1 \cdot \dfrac{1}{1} = 1$.
Tags: limit, trig

### Q: What is the Squeeze Theorem?
A: If $g(x) \le f(x) \le h(x)$ near $a$, and $\lim_{x \to a} g(x) = \lim_{x \to a} h(x) = L$, then $\lim_{x \to a} f(x) = L$ too. A function trapped between two functions with the same limit has no choice but to share it.
Tags: limit, squeeze-theorem

### Q: Evaluate $\lim_{x \to 0} x^2 \sin\left(\dfrac{1}{x}\right)$.
A: $\sin(1/x)$ oscillates between $-1$ and $1$, so $-x^2 \le x^2 \sin(1/x) \le x^2$. Both bounds tend to $0$, so by the Squeeze Theorem the limit is $0$ — even though $\sin(1/x)$ alone has no limit at $0$.
Tags: limit, squeeze-theorem, oscillation

### Q: Why does $\lim_{x \to 0} \sin\left(\dfrac{1}{x}\right)$ not exist?
A: As $x \to 0$, $1/x$ races through infinitely many periods, so $\sin(1/x)$ oscillates between $-1$ and $1$ faster and faster without settling on any single value. Oscillation is one of the three classic ways a limit fails to exist (with jumps and infinite blow-ups).
Tags: limit, oscillation, dne

### Q: What does $\lim_{x \to a} f(x) = \infty$ mean, and does that limit "exist"?
A: It means $f(x)$ grows without bound as $x \to a$; the graph has a vertical asymptote at $x = a$. Strictly the limit does not exist as a finite number — writing $= \infty$ describes **how** it fails, which is more informative than just "DNE".
Tags: limit, infinite, asymptote

### Q: Evaluate $\lim_{x \to 0^+} \dfrac{1}{x}$ and $\lim_{x \to 0^-} \dfrac{1}{x}$.
A: From the right, $1/x$ is huge and positive: $+\infty$. From the left, huge and negative: $-\infty$. The sides disagree, so the two-sided limit does not exist.
Tags: limit, one-sided, infinite

### Q: Evaluate $\lim_{x \to 2^+} \dfrac{1}{x-2}$ and $\lim_{x \to 2^-} \dfrac{1}{x-2}$.
A: Just right of $2$, $x - 2$ is tiny and positive, so the fraction is $+\infty$. Just left of $2$, $x - 2$ is tiny and negative, so it is $-\infty$. Vertical asymptote at $x = 2$.
Tags: limit, one-sided, infinite, asymptote

### Q: Evaluate $\lim_{x \to \infty} \dfrac{3x^2 + 1}{x^2 - 5}$.
A: Divide top and bottom by the highest power, $x^2$: $\dfrac{3 + 1/x^2}{1 - 5/x^2} \to \dfrac{3 + 0}{1 - 0} = 3$. For rational functions, compare leading terms: same degree $\Rightarrow$ ratio of leading coefficients.
Tags: limit, at-infinity, rational

### Q: For a rational function as $x \to \infty$, how do the degrees decide the limit?
A: Numerator degree **smaller**: limit $0$. **Equal**: ratio of leading coefficients. **Larger**: $\pm\infty$ (sign from the leading terms). Example: $\dfrac{x}{x^2+1} \to 0$, $\dfrac{2x^2}{x^2} \to 2$, $\dfrac{x^3}{x^2} \to \infty$.
Tags: limit, at-infinity, rational

### Q: Evaluate $\lim_{x \to \infty} \dfrac{1}{x}$ and $\lim_{x \to -\infty} e^x$.
A: Both are $0$. As $x$ grows, $1/x$ shrinks toward $0$ (horizontal asymptote $y = 0$). As $x \to -\infty$, $e^x$ decays toward $0$ but stays positive.
Tags: limit, at-infinity, asymptote

### Q: What are the three conditions for $f$ to be continuous at $x = a$?
A: 1. $f(a)$ is defined. 2. $\lim_{x \to a} f(x)$ exists. 3. They are equal: $\lim_{x \to a} f(x) = f(a)$.
All three must hold; failing any one means a discontinuity at $a$.
Tags: limit, continuity, definition

### Q: Name the three types of discontinuity and give an example of each.
A: **Removable** (hole): $\dfrac{x^2-1}{x-1}$ at $x = 1$ — limit exists, value missing or wrong.
**Jump**: a piecewise function whose left and right limits differ.
**Infinite**: $\dfrac{1}{x}$ at $x = 0$ — vertical asymptote.
Tags: limit, continuity, discontinuity

### Q: For which value of $c$ is $f(x) = \begin{cases} x + c & x < 2 \\ 3x & x \ge 2 \end{cases}$ continuous at $x = 2$?
A: Left limit: $2 + c$. Value and right limit: $3(2) = 6$. Continuity needs $2 + c = 6$, so $c = 4$.
Tags: limit, continuity, piecewise

### Q: What does the Intermediate Value Theorem say?
A: If $f$ is **continuous** on $[a, b]$ and $N$ is any value between $f(a)$ and $f(b)$, then there is a point $c$ in $(a, b)$ with $f(c) = N$. A continuous graph cannot jump over a height — it must pass through it. This is how we prove equations like $x^3 + x = 1$ have solutions.
Tags: limit, ivt, continuity

### Q: Use the IVT to show $x^3 - x - 1 = 0$ has a root between $1$ and $2$.
A: Let $f(x) = x^3 - x - 1$, a polynomial, so continuous. $f(1) = -1 < 0$ and $f(2) = 5 > 0$. Since $0$ lies between $-1$ and $5$, the IVT guarantees a $c$ in $(1, 2)$ with $f(c) = 0$.
Tags: limit, ivt

### Q: State the limit laws for sums, products, and quotients.
A: If $\lim f = L$ and $\lim g = M$ (both finite), then $\lim (f + g) = L + M$, $\lim (fg) = LM$, and $\lim \dfrac{f}{g} = \dfrac{L}{M}$ **provided $M \ne 0$**. The quotient law is exactly what fails in the $\dfrac{0}{0}$ case.
Tags: limit, limit-laws

### Q: Evaluate $\lim_{x \to 4} \dfrac{x - 4}{\sqrt{x} - 2}$.
A: Multiply by the conjugate $\sqrt{x} + 2$: $\dfrac{(x-4)(\sqrt{x}+2)}{x - 4} = \sqrt{x} + 2 \to 2 + 2 = 4$.
Alternatively note $x - 4 = (\sqrt{x}-2)(\sqrt{x}+2)$ and cancel.
Tags: limit, rationalizing, conjugate

### Q: In the epsilon-delta definition, what are $\varepsilon$ and $\delta$ doing?
A: $\lim_{x \to a} f(x) = L$ means: for every tolerance $\varepsilon > 0$ on the **output** ($|f(x) - L| < \varepsilon$), there is a distance $\delta > 0$ on the **input** such that $0 < |x - a| < \delta$ guarantees it. You name how close the output must be; I can always find how close the input needs to be. Note $0 < |x-a|$: $x = a$ itself is excluded.
Tags: limit, epsilon-delta, definition
