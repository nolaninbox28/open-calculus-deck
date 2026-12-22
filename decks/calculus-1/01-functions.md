# Calculus I

## Functions

### Q: What is a function, exactly?
A: A rule that assigns to **each** input in its domain **exactly one** output. One input can never produce two different outputs — that single fact is what the vertical line test checks.
Tags: function, definition

### Q: If $f(x) = x^2 - 3x$, what is $f(-2)$?
A: Substitute $-2$ everywhere $x$ appears: $f(-2) = (-2)^2 - 3(-2) = 4 + 6 = 10$.
Trap: $(-2)^2 = 4$, not $-4$.
Tags: function, evaluation

### Q: If $f(x) = x^2$, why is $f(x+h)$ not equal to $f(x) + f(h)$?
A: The whole expression $x+h$ is the input: $f(x+h) = (x+h)^2 = x^2 + 2xh + h^2$, while $f(x) + f(h) = x^2 + h^2$. The cross term $2xh$ is missing from the second one. Functions do not distribute over addition (unless they are linear through the origin).
Tags: function, trap, evaluation

### Q: What are the domain and range of a function?
A: **Domain**: the set of inputs the function accepts. **Range**: the set of outputs it actually produces.
Example: for $f(x) = x^2$, the domain is all real numbers, but the range is $[0, \infty)$ because a square is never negative.
Tags: function, domain, range

### Q: Find the domain of $f(x) = \dfrac{1}{x-3}$.
A: Division by zero is undefined, so exclude $x = 3$. Domain: $(-\infty, 3) \cup (3, \infty)$.
Tags: function, domain, rational

### Q: Find the domain of $g(x) = \sqrt{x-2}$.
A: The quantity under a square root must be nonnegative: $x - 2 \ge 0$, so $x \ge 2$. Domain: $[2, \infty)$.
Tags: function, domain, radical

### Q: Find the domain of $h(x) = \dfrac{\sqrt{x+1}}{x-4}$.
A: Both restrictions apply: $x + 1 \ge 0$ (so $x \ge -1$) **and** $x \ne 4$. Domain: $[-1, 4) \cup (4, \infty)$.
Tags: function, domain

### Q: Find the domain of $f(x) = \ln(x^2 - 9)$.
A: The logarithm needs a **positive** argument: $x^2 - 9 > 0$, i.e. $|x| > 3$. Domain: $(-\infty, -3) \cup (3, \infty)$.
Note the strict inequality — $\ln 0$ is undefined, unlike $\sqrt{0}$.
Tags: function, domain, logarithm

### Q: How does the vertical line test work?
A: A graph represents a function if **every** vertical line intersects it **at most once**. Two intersections would mean one input with two outputs.
Example: $x = y^2$ fails (the line $x = 4$ hits $y = 2$ and $y = -2$), so $y$ is not a function of $x$ there.
Tags: function, graph

### Q: What does the graph of $y = f(x) + 2$ look like compared with $y = f(x)$?
A: The same graph shifted **up** 2 units. Adding outside the function moves the graph vertically: $f(x) + k$ shifts up by $k$ (down if $k$ is negative).
Tags: function, transformations, graph

### Q: What does the graph of $y = f(x - 3)$ look like compared with $y = f(x)$?
A: The same graph shifted **right** 3 units. Inside changes act opposite to intuition: $f(x - h)$ shifts right by $h$, and $f(x + h)$ shifts left by $h$, because you need a larger $x$ to feed the function the same input as before.
Tags: function, transformations, graph, trap

### Q: How do $y = -f(x)$ and $y = f(-x)$ differ?
A: $y = -f(x)$ reflects the graph across the **x-axis** (outputs flip sign). $y = f(-x)$ reflects across the **y-axis** (inputs flip sign).
Tags: function, transformations, graph

### Q: What does $y = 2f(x)$ do to the graph of $f$, and what does $y = f(2x)$ do?
A: $y = 2f(x)$ stretches the graph **vertically** by a factor of 2. $y = f(2x)$ compresses it **horizontally** by a factor of 2 (the function reaches each output twice as fast). Outside = vertical, inside = horizontal and inverted.
Tags: function, transformations, graph

### Q: When is a function even, and when is it odd?
A: **Even**: $f(-x) = f(x)$ for all $x$ in the domain — symmetric about the y-axis. Example: $x^2$, $\cos x$.
**Odd**: $f(-x) = -f(x)$ — symmetric about the origin. Example: $x^3$, $\sin x$.
Most functions are neither.
Tags: function, symmetry

### Q: Is $f(x) = x^3 + x$ even, odd, or neither?
A: $f(-x) = (-x)^3 + (-x) = -x^3 - x = -(x^3 + x) = -f(x)$, so $f$ is **odd**.
Tags: function, symmetry

### Q: What does it mean for $f$ to be increasing on an interval?
A: For any two inputs in the interval, the larger input gives the larger output: if $x_1 < x_2$ then $f(x_1) < f(x_2)$. On the graph, you move up as you move right.
Tags: function, monotonicity

### Q: Let $f(x) = x + 1$ and $g(x) = x^2$. Find $(f \circ g)(x)$ and $(g \circ f)(x)$.
A: $(f \circ g)(x) = f(g(x)) = x^2 + 1$.
$(g \circ f)(x) = g(f(x)) = (x+1)^2 = x^2 + 2x + 1$.
Composition is **not** commutative — order matters.
Tags: function, composition

### Q: Find the domain of $(f \circ g)(x)$ where $f(x) = \sqrt{x}$ and $g(x) = x - 5$.
A: $(f \circ g)(x) = \sqrt{x-5}$, and the inside must satisfy $x - 5 \ge 0$. Domain: $[5, \infty)$.
Rule: an input must be in the domain of $g$ **and** its output $g(x)$ must be in the domain of $f$.
Tags: function, composition, domain

### Q: What is the inverse of a function, and when does it exist?
A: $f^{-1}$ undoes $f$: $f^{-1}(f(x)) = x$ and $f(f^{-1}(x)) = x$. It exists (as a function) exactly when $f$ is **one-to-one** — each output comes from only one input, i.e. the graph passes the horizontal line test.
Warning: $f^{-1}(x)$ is not $\dfrac{1}{f(x)}$.
Tags: function, inverse, trap

### Q: Find the inverse of $f(x) = 2x + 6$.
A: Set $y = 2x + 6$, swap $x$ and $y$: $x = 2y + 6$, then solve: $y = \dfrac{x - 6}{2}$. So $f^{-1}(x) = \dfrac{x-6}{2}$.
Check: $f(f^{-1}(x)) = 2 \cdot \dfrac{x-6}{2} + 6 = x$. ✓
Tags: function, inverse

### Q: How are the graphs of $f$ and $f^{-1}$ related?
A: They are mirror images across the line $y = x$, because inverting swaps the coordinates of every point: $(a, b)$ on $f$ becomes $(b, a)$ on $f^{-1}$. The domain of $f^{-1}$ is the range of $f$, and vice versa.
Tags: function, inverse, graph

### Q: Why does $f(x) = x^2$ have no inverse on all real numbers, and how is $\sqrt{x}$ defined anyway?
A: $f(2) = f(-2) = 4$, so $f$ is not one-to-one — an inverse would have to send $4$ to both $2$ and $-2$. Restricting the domain to $[0, \infty)$ fixes this, and the inverse of that restricted function is $\sqrt{x}$, which returns the **nonnegative** root.
Tags: function, inverse, domain

### Q: Evaluate the piecewise function $f(x) = \begin{cases} x+1 & x < 0 \\ x^2 & x \ge 0 \end{cases}$ at $x = -3$, $x = 0$, and $x = 3$.
A: $f(-3) = -3 + 1 = -2$ (first rule, since $-3 < 0$).
$f(0) = 0^2 = 0$ (second rule, since $0 \ge 0$ — check which piece owns the boundary).
$f(3) = 3^2 = 9$.
Tags: function, piecewise, evaluation

### Q: What is the range of $f(x) = |x - 1| + 2$?
A: $|x-1| \ge 0$, so $f(x) \ge 2$, and every value $\ge 2$ is reached. Range: $[2, \infty)$. The graph is a V with vertex at $(1, 2)$.
Tags: function, range, absolute-value

### Q: Solve $|x - 3| = 5$.
A: The distance from $x$ to $3$ is $5$, so $x - 3 = 5$ or $x - 3 = -5$, giving $x = 8$ or $x = -2$.
Tags: function, absolute-value, equations

### Q: What is the difference between $f(x) = \dfrac{x^2 - 1}{x - 1}$ and $g(x) = x + 1$?
A: They agree everywhere **except** $x = 1$: $f$ is undefined at $x = 1$ (division by zero), while $g(1) = 2$. Cancelling $\dfrac{(x-1)(x+1)}{x-1}$ to $x+1$ is only valid for $x \ne 1$. The graph of $f$ is the line $y = x+1$ with a hole at $(1, 2)$ — this exact hole is what limits are about.
Tags: function, rational, domain, trap

### Q: A taxi charges a \$3 base fare plus \$2 per mile. Write the cost as a function and state a sensible domain.
A: $C(m) = 3 + 2m$ dollars for $m$ miles. Mathematically the domain is all reals, but in context $m \ge 0$ — always check whether the problem wants the mathematical domain or the practical one.
Tags: function, modeling, domain

### Q: If $f$ is one-to-one and $f(3) = 7$, what is $f^{-1}(7)$?
A: $3$. The inverse swaps input and output: $f$ sends $3 \to 7$, so $f^{-1}$ sends $7 \to 3$. No formula needed.
Tags: function, inverse

### Q: What are the domain and range of $f(x) = e^x$, and of its inverse $g(x) = \ln x$?
A: $e^x$: domain $(-\infty, \infty)$, range $(0, \infty)$ — exponentials are always positive.
$\ln x$: domain $(0, \infty)$, range $(-\infty, \infty)$ — exactly swapped, as inverses must be.
Tags: function, exponential, logarithm, domain, range

### Q: Simplify the difference quotient $\dfrac{f(x+h) - f(x)}{h}$ for $f(x) = x^2$.
A: $\dfrac{(x+h)^2 - x^2}{h} = \dfrac{2xh + h^2}{h} = 2x + h$ (valid for $h \ne 0$).
This is the average rate of change of $f$ over $[x, x+h]$; letting $h \to 0$ later gives the derivative $2x$.
Tags: function, difference-quotient, preview-derivative
