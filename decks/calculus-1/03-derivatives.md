# Calculus I

## Derivatives

### Q: What is the derivative $f'(a)$, in plain words?
A: The instantaneous rate of change of $f$ at $a$ — equivalently, the slope of the tangent line to the graph at $(a, f(a))$.
Tags: derivative, definition

### Q: State the limit definition of $f'(a)$.
A: $f'(a) = \lim_{h \to 0} \dfrac{f(a+h) - f(a)}{h}$, when this limit exists. The quotient is the slope of a secant line; the limit is the slope of the tangent line.
Tags: derivative, definition, limit

### Q: Use the limit definition to find the derivative of $f(x) = x^2$.
A: $\dfrac{(x+h)^2 - x^2}{h} = \dfrac{2xh + h^2}{h} = 2x + h \to 2x$ as $h \to 0$. So $f'(x) = 2x$.
Tags: derivative, definition, worked-example

### Q: What is the derivative of a constant, and why?
A: $0$. A constant function never changes, so its rate of change is zero everywhere; its graph is a horizontal line with slope $0$.
Tags: derivative, rules

### Q: State the power rule.
A: If $f(x) = x^n$, then $f'(x) = n x^{n-1}$: bring the exponent down as a coefficient and reduce the exponent by $1$. It works for negative and fractional exponents too, where defined.
Tags: derivative, power-rule

### Q: Differentiate $f(x) = \sqrt{x}$.
A: Write $\sqrt{x} = x^{1/2}$, then $f'(x) = \dfrac{1}{2} x^{-1/2} = \dfrac{1}{2\sqrt{x}}$ for $x > 0$. Rewrite roots and reciprocals as powers before differentiating.
Tags: derivative, power-rule, trap

### Q: Differentiate $f(x) = \dfrac{1}{x^3}$.
A: Write $\dfrac{1}{x^3} = x^{-3}$, then $f'(x) = -3x^{-4} = -\dfrac{3}{x^4}$.
Tags: derivative, power-rule

### Q: Differentiate $f(x) = 4x^3 - 5x + 7$.
A: Term by term: $f'(x) = 12x^2 - 5$. The derivative of a sum is the sum of the derivatives, constant multiples pull out, and the constant $7$ vanishes.
Tags: derivative, rules, worked-example

### Q: What are the derivatives of $e^x$ and $\ln x$?
A: $\dfrac{d}{dx} e^x = e^x$ — it is its own derivative. $\dfrac{d}{dx} \ln x = \dfrac{1}{x}$ for $x > 0$.
Tags: derivative, exponential, logarithm

### Q: What are the derivatives of $\sin x$ and $\cos x$?
A: $\dfrac{d}{dx} \sin x = \cos x$ and $\dfrac{d}{dx} \cos x = -\sin x$. These formulas require $x$ in **radians**.
Tags: derivative, trig, trap

### Q: State the product rule.
A: $(fg)' = f'g + fg'$: derivative of the first times the second, plus the first times derivative of the second. It is **not** $f'g'$.
Tags: derivative, product-rule, trap

### Q: Differentiate $f(x) = x^2 \sin x$.
A: By the product rule: $f'(x) = 2x \sin x + x^2 \cos x$.
Tags: derivative, product-rule, worked-example

### Q: State the quotient rule.
A: $\left(\dfrac{f}{g}\right)' = \dfrac{f'g - fg'}{g^2}$, where $g(x) \ne 0$. The order in the numerator matters — it is low-d-high minus high-d-low over low squared.
Tags: derivative, quotient-rule

### Q: Differentiate $f(x) = \dfrac{x}{x+1}$.
A: $f'(x) = \dfrac{1 \cdot (x+1) - x \cdot 1}{(x+1)^2} = \dfrac{1}{(x+1)^2}$.
Tags: derivative, quotient-rule, worked-example

### Q: State the chain rule.
A: If $y = f(g(x))$, then $\dfrac{dy}{dx} = f'(g(x)) \cdot g'(x)$: differentiate the outer function (leaving the inside alone), then multiply by the derivative of the inside.
Tags: derivative, chain-rule

### Q: Differentiate $f(x) = (3x^2 + 1)^5$.
A: Outer power first, then the inside: $f'(x) = 5(3x^2+1)^4 \cdot 6x = 30x(3x^2+1)^4$. Forgetting the $6x$ is the classic chain-rule trap.
Tags: derivative, chain-rule, trap

### Q: Differentiate $f(x) = e^{2x}$.
A: $f'(x) = e^{2x} \cdot 2 = 2e^{2x}$. The exponential copies itself; the chain rule adds the derivative of the exponent.
Tags: derivative, chain-rule, exponential

### Q: Differentiate $f(x) = \ln(3x)$.
A: $f'(x) = \dfrac{1}{3x} \cdot 3 = \dfrac{1}{x}$. In general $\dfrac{d}{dx} \ln(g(x)) = \dfrac{g'(x)}{g(x)}$.
Tags: derivative, chain-rule, logarithm

### Q: Differentiate $f(x) = \sin(x^2)$.
A: $f'(x) = \cos(x^2) \cdot 2x = 2x\cos(x^2)$. Note this is different from $(\sin x)^2$, whose derivative is $2\sin x \cos x$.
Tags: derivative, chain-rule, trig, trap

### Q: If $f$ is differentiable at $a$, must $f$ be continuous at $a$?
A: Yes. Differentiability implies continuity: if $f'(a)$ exists, then $\lim_{x \to a} f(x) = f(a)$. A jump or hole makes the difference quotient blow up or misbehave.
Tags: derivative, continuity

### Q: If $f$ is continuous at $a$, must $f$ be differentiable at $a$?
A: No. $f(x) = |x|$ is continuous at $0$ but has a corner there: the left slope is $-1$ and the right slope is $1$, so $f'(0)$ does not exist. Continuity is necessary but not sufficient.
Tags: derivative, continuity, trap

### Q: Name three ways a function can fail to be differentiable at a point.
A: A **corner** (left and right slopes differ, like $|x|$ at $0$), a **cusp or vertical tangent** (slope grows without bound), and a **discontinuity** (jump, hole, or asymptote).
Tags: derivative, definition

### Q: Find the equation of the tangent line to $y = x^2$ at $x = 3$.
A: The point is $(3, 9)$ and the slope is $f'(3) = 2 \cdot 3 = 6$. Tangent line: $y - 9 = 6(x - 3)$, i.e. $y = 6x - 9$.
Tags: derivative, tangent-line, worked-example

### Q: A ball's height is $s(t) = -5t^2 + 20t$ meters. What is its velocity at $t = 1$, and when is it instantaneously at rest?
A: Velocity is $s'(t) = -10t + 20$, so $s'(1) = 10$ m/s upward. It is at rest when $-10t + 20 = 0$, i.e. $t = 2$ s, at the top of its flight.
Tags: derivative, applications, velocity

### Q: What does $f'(x) > 0$ on an interval tell you about $f$?
A: $f$ is **increasing** on that interval. Similarly $f'(x) < 0$ means $f$ is decreasing, and $f'(x) = 0$ at an isolated point often marks a local max or min (but not always).
Tags: derivative, applications, increasing

### Q: What is the second derivative $f''(x)$, and what does its sign mean?
A: $f''$ is the derivative of $f'$: the rate at which the slope itself changes. $f''(x) > 0$ means the graph is concave up (curving upward, like $x^2$); $f''(x) < 0$ means concave down.
Tags: derivative, second-derivative, concavity

### Q: Differentiate $f(x) = x^x$ — why do the power and exponential rules both fail?
A: The base and exponent both vary, so neither rule applies directly. Use logarithmic differentiation: $\ln f = x \ln x$, so $\dfrac{f'}{f} = \ln x + 1$ and $f'(x) = x^x(\ln x + 1)$ for $x > 0$.
Tags: derivative, logarithmic-differentiation, trap

### Q: What is implicit differentiation for, in one sentence?
A: It finds $\dfrac{dy}{dx}$ when $y$ is defined by an equation like $x^2 + y^2 = 25$ instead of solved for explicitly: differentiate both sides with respect to $x$, treating $y$ as a function of $x$ (so $\dfrac{d}{dx} y^2 = 2y \dfrac{dy}{dx}$), then solve for $\dfrac{dy}{dx}$.
Tags: derivative, implicit-differentiation

### Q: For $x^2 + y^2 = 25$, find $\dfrac{dy}{dx}$.
A: Differentiate both sides: $2x + 2y \dfrac{dy}{dx} = 0$, so $\dfrac{dy}{dx} = -\dfrac{x}{y}$ (for $y \ne 0$). At $(3, 4)$ the slope is $-\dfrac{3}{4}$.
Tags: derivative, implicit-differentiation, worked-example

### Q: Why is $\dfrac{d}{dx} \tan x = \sec^2 x$?
A: Write $\tan x = \dfrac{\sin x}{\cos x}$ and apply the quotient rule: $\dfrac{\cos x \cos x - \sin x (-\sin x)}{\cos^2 x} = \dfrac{\cos^2 x + \sin^2 x}{\cos^2 x} = \dfrac{1}{\cos^2 x} = \sec^2 x$.
Tags: derivative, trig, quotient-rule
