# Calculus I

## Applications of Derivatives

### Q: What is a critical number of $f$?
A: A number $c$ in the domain of $f$ where $f'(c) = 0$ or $f'(c)$ does not exist. Both cases count — a corner or cusp can be a peak even though no derivative exists there.
Tags: applications, critical-points, trap

### Q: What does Fermat's theorem say, and what does it not say?
A: If $f$ has a local maximum or minimum at an interior point $c$ and $f'(c)$ exists, then $f'(c) = 0$. It does **not** say every point with $f'(c) = 0$ is an extremum: $f(x) = x^3$ has $f'(0) = 0$ but no local extremum at $0$.
Tags: applications, extrema, trap

### Q: State the Extreme Value Theorem.
A: If $f$ is continuous on a closed interval $[a, b]$, then $f$ attains both an absolute maximum and an absolute minimum somewhere on $[a, b]$. Continuity and a closed, bounded interval are both essential.
Tags: applications, extrema, theorem

### Q: How do you find absolute extrema on a closed interval?
A: Evaluate $f$ at every critical number inside the interval **and** at both endpoints; the largest value is the absolute maximum and the smallest is the absolute minimum. Forgetting the endpoints is the classic way to lose these points.
Tags: applications, extrema, trap

### Q: State Rolle's theorem.
A: If $f$ is continuous on $[a, b]$, differentiable on $(a, b)$, and $f(a) = f(b)$, then there is a point $c$ in $(a, b)$ with $f'(c) = 0$ — somewhere the tangent line is horizontal.
Tags: applications, mean-value-theorem, theorem

### Q: State the Mean Value Theorem in plain words.
A: If $f$ is continuous on $[a, b]$ and differentiable on $(a, b)$, then at some point $c$ in $(a, b)$ the instantaneous rate $f'(c)$ equals the average rate $\dfrac{f(b) - f(a)}{b - a}$. Somewhere, you were travelling exactly at your average speed.
Tags: applications, mean-value-theorem, theorem

### Q: For $f(x) = x^2$ on $[1, 3]$, find the point $c$ promised by the Mean Value Theorem.
A: The average rate is $\dfrac{f(3) - f(1)}{3 - 1} = \dfrac{9 - 1}{2} = 4$. Solve $f'(c) = 2c = 4$, so $c = 2$, which lies in $(1, 3)$ as promised.
Tags: applications, mean-value-theorem, worked-example

### Q: How does the sign of $f'$ tell you where $f$ increases or decreases?
A: Where $f'(x) > 0$, $f$ is increasing; where $f'(x) < 0$, $f$ is decreasing. Test one point in each interval between critical numbers — the sign cannot change inside such an interval.
Tags: applications, monotonicity

### Q: State the First Derivative Test.
A: At a critical number $c$: if $f'$ changes from positive to negative, $f$ has a local maximum at $c$; negative to positive gives a local minimum; no sign change means no local extremum.
Tags: applications, extrema

### Q: State the Second Derivative Test.
A: If $f'(c) = 0$ and $f''(c) > 0$, then $f$ has a local minimum at $c$ (the graph curves upward). If $f'(c) = 0$ and $f''(c) < 0$, then $f$ has a local maximum at $c$.
Tags: applications, extrema

### Q: What if $f'(c) = 0$ and $f''(c) = 0$?
A: The Second Derivative Test is inconclusive — all three outcomes are possible. At $0$: $x^4$ has a local minimum, $-x^4$ has a local maximum, and $x^3$ has neither. Fall back to the First Derivative Test.
Tags: applications, extrema, trap

### Q: How does $f''$ describe concavity?
A: Where $f''(x) > 0$ the graph is concave up (it bends upward, like a cup); where $f''(x) < 0$ it is concave down (like a cap). Concavity is about how the slope itself is changing.
Tags: applications, concavity

### Q: What is an inflection point?
A: A point on the graph where the concavity changes — from up to down or down to up. Merely having $f''(c) = 0$ is not enough: for $f(x) = x^4$, $f''(0) = 0$ but the graph is concave up on both sides, so $0$ is not an inflection point.
Tags: applications, concavity, trap

### Q: Find the inflection point of $f(x) = x^3 - 3x$.
A: $f'(x) = 3x^2 - 3$ and $f''(x) = 6x$. Since $f''$ changes sign at $x = 0$ (negative before, positive after), the inflection point is $(0, f(0)) = (0, 0)$.
Tags: applications, concavity, worked-example

### Q: Find the local extrema of $f(x) = x^3 - 3x$.
A: $f'(x) = 3x^2 - 3 = 3(x - 1)(x + 1)$, so the critical numbers are $x = -1$ and $x = 1$. The sign of $f'$ goes positive, negative, positive, so there is a local maximum at $x = -1$ with $f(-1) = 2$, and a local minimum at $x = 1$ with $f(1) = -2$.
Tags: applications, extrema, worked-example

### Q: Find the absolute extrema of $f(x) = x^3 - 3x$ on $[0, 2]$.
A: Check the critical number $x = 1$ and the endpoints: $f(0) = 0$, $f(1) = -2$, $f(2) = 2$. The absolute maximum is $2$ at $x = 2$ (an endpoint) and the absolute minimum is $-2$ at $x = 1$.
Tags: applications, extrema, worked-example

### Q: When can you use L'Hospital's rule?
A: Only for a quotient whose limit has the indeterminate form $\dfrac{0}{0}$ or $\dfrac{\infty}{\infty}$ (with the usual differentiability conditions). Then $\lim \dfrac{f(x)}{g(x)} = \lim \dfrac{f'(x)}{g'(x)}$ if the latter limit exists. Other forms — $0 \cdot \infty$, $\infty - \infty$, $1^{\infty}$ — must first be rewritten as a quotient.
Tags: applications, lhopital, trap

### Q: Evaluate $\lim_{x \to 0} \dfrac{e^x - 1}{x}$.
A: This is $\dfrac{0}{0}$, so by L'Hospital's rule it equals $\lim_{x \to 0} \dfrac{e^x}{1} = 1$. This is really the derivative of $e^x$ at $0$ in disguise.
Tags: applications, lhopital, worked-example

### Q: Evaluate $\lim_{x \to \infty} \dfrac{\ln x}{x}$.
A: This is $\dfrac{\infty}{\infty}$, so L'Hospital's rule gives $\lim_{x \to \infty} \dfrac{1/x}{1} = 0$. Logarithms grow more slowly than any positive power of $x$.
Tags: applications, lhopital, worked-example

### Q: If $s(t)$ is position, what are velocity and acceleration?
A: Velocity is $v(t) = s'(t)$, the rate of change of position; acceleration is $a(t) = v'(t) = s''(t)$, the rate of change of velocity. Speed is $|v(t)|$ — it ignores direction, velocity does not.
Tags: applications, motion, trap

### Q: A particle has position $s(t) = t^3 - 6t^2 + 9t$. When is it at rest?
A: $v(t) = s'(t) = 3t^2 - 12t + 9 = 3(t - 1)(t - 3)$, so the particle is at rest when $v(t) = 0$, at $t = 1$ and $t = 3$.
Tags: applications, motion, worked-example

### Q: What is the linearization of $f$ at $x = a$, and why use it?
A: $L(x) = f(a) + f'(a)(x - a)$, the tangent line at $a$. Near $a$, $f(x) \approx L(x)$, which turns hard values into easy arithmetic.
Tags: applications, linearization

### Q: Use linearization to approximate $\sqrt{4.1}$.
A: For $f(x) = \sqrt{x}$ at $a = 4$: $f(4) = 2$ and $f'(x) = \dfrac{1}{2\sqrt{x}}$, so $f'(4) = \dfrac{1}{4}$. Then $\sqrt{4.1} \approx 2 + \dfrac{1}{4}(0.1) = 2.025$. (The true value is about $2.0248$.)
Tags: applications, linearization, worked-example

### Q: What is the differential $dy$, and how does it differ from $\Delta y$?
A: $dy = f'(x) \, dx$ is the change predicted by the tangent line when $x$ changes by $dx$; $\Delta y = f(x + dx) - f(x)$ is the actual change. For small $dx$, $dy \approx \Delta y$.
Tags: applications, differentials

### Q: What are the steps for a related-rates problem?
A: (1) Draw and label quantities that change with time. (2) Write an equation relating them, valid at all times. (3) Differentiate both sides with respect to $t$. (4) Only then substitute the given values — substituting first freezes a changing quantity into a constant.
Tags: applications, related-rates, trap

### Q: A 10 ft ladder slides down a wall. When its base is 6 ft from the wall and moving away at 1 ft/s, how fast is the top sliding down?
A: With base $x$ and top height $y$, $x^2 + y^2 = 100$. When $x = 6$, $y = 8$. Differentiating: $2x \dfrac{dx}{dt} + 2y \dfrac{dy}{dt} = 0$, so $\dfrac{dy}{dt} = -\dfrac{x}{y} \dfrac{dx}{dt} = -\dfrac{6}{8}(1) = -0.75$ ft/s. The negative sign means the height is decreasing: the top slides down at $0.75$ ft/s.
Tags: applications, related-rates, worked-example

### Q: A circle's radius grows at 2 cm/s. How fast is its area growing when the radius is 5 cm?
A: $A = \pi r^2$, so $\dfrac{dA}{dt} = 2\pi r \dfrac{dr}{dt} = 2\pi (5)(2) = 20\pi$ cm$^2$/s, about $62.8$ cm$^2$/s.
Tags: applications, related-rates, worked-example

### Q: What are the steps for an optimization problem?
A: (1) Name the quantity to maximize or minimize and the variables. (2) Use the constraint to write it as a function of one variable. (3) Note the domain, including endpoints. (4) Find critical numbers, then compare values at critical numbers and endpoints (or use a derivative test on an open domain).
Tags: applications, optimization

### Q: A rectangle has perimeter 40. What dimensions maximize its area?
A: If one side is $x$, the other is $20 - x$, so $A(x) = x(20 - x) = 20x - x^2$ for $0 \le x \le 20$. Then $A'(x) = 20 - 2x = 0$ gives $x = 10$, so the rectangle is a $10 \times 10$ square with area $100$ — larger than the endpoint areas of $0$.
Tags: applications, optimization, worked-example

### Q: What should you check before sketching the graph of a function?
A: Domain and intercepts; symmetry if any; vertical and horizontal asymptotes from limits; where $f'$ is positive, negative, or zero (increasing, decreasing, local extrema); and where $f''$ is positive or negative (concavity and inflection points). The derivative information is what turns plotted points into a correct shape.
Tags: applications, curve-sketching
