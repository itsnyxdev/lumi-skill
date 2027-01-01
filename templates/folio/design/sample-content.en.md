---
template: folio
lang: en
dir: ltr
chapter: "02"
title: "Fourier Series and Dirichlet Convergence"
subtitle: "Periodic representation, coefficient decay, and partial-sum behavior near discontinuities"
meta:
  subject: "Real and Harmonic Analysis"
  sections: "Sections 2.1 to 2.4"
  level: "Upper-Division Undergraduate & First-Year Graduate"
---

# Fourier Series and Dirichlet Convergence

Every $2\pi$-periodic, piecewise continuously differentiable function recovers its exact value from its Fourier series at every point of continuity and converges to the arithmetic mean of its one-sided limits, $\frac{1}{2}[f(x^+) + f(x^-)]$, at each jump discontinuity. Smoothness governs how rapidly the Fourier coefficients decay, whereas even a single jump locks a permanent 8.95% overshoot of the jump height in the supremum norm.

> “The equations of the propagation of heat express the most simple conditions, and the functions which represent the movement of heat are capable of taking arbitrary forms.”
> — Joseph Fourier, *The Analytical Theory of Heat* (1822) [Source: Fourier, 1822]

## 2.1 Orthogonality and the Euler–Fourier Coefficients

For a real-valued, $2\pi$-periodic function $f$ that is Riemann integrable on $[-\pi, \pi]$, the trigonometric system $\{1, \cos(nx), \sin(nx)\}_{n \ge 1}$ is pairwise orthogonal [Source: Stein & Shakarchi, Ch. 2].[^1] The product of any two distinct basis elements integrates to zero over a full period; consequently, orthogonal projection extracts each harmonic coefficient independently of all others.

[^1]: **Historical context.** Joseph Fourier introduced trigonometric series in his 1807 memoir to the Institut de France and published *Théorie analytique de la chaleur* in 1822. Lagrange objected to representing discontinuous profiles with smooth cosines; rigorous justification arrived only after Cauchy and Dirichlet formalized continuity and integration.

> [!FORMULA] Equations 2.1–2.3 · Euler–Fourier Coefficient Integrals
> $$f(x) \sim \frac{a_0}{2} + \sum_{n=1}^{\infty} \bigl[\, a_n \cos(nx) + b_n \sin(nx) \,\bigr] \qquad \text{(2.1)}$$
> $$a_n = \frac{1}{\pi} \int_{-\pi}^{\pi} f(x)\cos(nx)\,dx \quad (n \ge 0) \qquad \text{(2.2)}$$
> $$b_n = \frac{1}{\pi} \int_{-\pi}^{\pi} f(x)\sin(nx)\,dx \quad (n \ge 1) \qquad \text{(2.3)}$$

The tilde notation $\sim$ in Eq. (2.1) is deliberate: it records a formal association between $f$ and its Fourier series before convergence has been proved. A continuous periodic function can in fact possess a Fourier series that diverges on a dense set of points, a phenomenon first constructed by du Bois-Reymond in 1873 [Source: Katznelson, Ch. I].

> [!TIP] Remark 2.1 · Parity and Halving the Integral
> If $f$ is even ($f(-x) = f(x)$), every sine coefficient vanishes ($b_n = 0$) and $a_n = \frac{2}{\pi}\int_{0}^{\pi} f(x)\cos(nx)\,dx$. Symmetrically, if $f$ is odd ($f(-x) = -f(x)$), then $a_n = 0$ for all $n \ge 0$ and $b_n = \frac{2}{\pi}\int_{0}^{\pi} f(x)\sin(nx)\,dx$.

## 2.2 Pointwise Convergence and the Dirichlet–Jordan Theorem

To replace the formal association $\sim$ with an equality, we impose mild regularity on $f$ and its first derivative.[^2] Denote the $N$-th partial sum by $S_N f(x) = \frac{a_0}{2} + \sum_{n=1}^{N} [a_n \cos(nx) + b_n \sin(nx)]$.

[^2]: **Dirichlet (1829).** In Crelle's Journal (Vol. 4), Peter Gustav Lejeune Dirichlet gave the first rigorous convergence proof for Fourier series by analyzing the Dirichlet kernel $D_N(t) = \frac{\sin((N + \frac{1}{2})t)}{2\sin(t/2)}$ and requiring only finitely many extrema and jump discontinuities per period.

> [!NOTE] Theorem 2.1 · Dirichlet–Jordan Pointwise Convergence
> Let $f$ be a $2\pi$-periodic function that is piecewise continuously differentiable on $[-\pi, \pi]$ (having at most finitely many jump discontinuities where both one-sided limits $f(x^+)$ and $f(x^-)$ and one-sided derivatives exist). Then at every $x \in \mathbb{R}$, the partial sums converge to ==the arithmetic mean of the left- and right-hand limits==:
> $$\lim_{N \to \infty} S_N f(x) = \frac{1}{2}\bigl[\, f(x^+) + f(x^-) \,\bigr].$$
> In particular, $S_N f(x) \to f(x)$ wherever $f$ is continuous [Source: Stein & Shakarchi, Ch. 2].

Analyzing the limiting behavior of $S_N f(x)$ rests directly on rewriting it as a convolution with the Dirichlet kernel.

> [!NOTE] Proposition 2.1 · Integral Representation via the Dirichlet Kernel
> For any Riemann-integrable, $2\pi$-periodic function $f$ and any integer $N \ge 0$,
> $$S_N f(x) = \frac{1}{\pi} \int_{-\pi}^{\pi} f(x - t)\, D_N(t)\,dt, \qquad D_N(t) = \frac{1}{2} + \sum_{n=1}^{N} \cos(nt) = \frac{\sin\bigl((N + \tfrac{1}{2})t\bigr)}{2\sin(t/2)}.$$

:::proof
**Proof.** Substituting Eqs. (2.2) and (2.3) into the definition of $S_N f(x)$ and interchanging the finite sum with the integral yields
$$S_N f(x) = \frac{1}{\pi} \int_{-\pi}^{\pi} f(y) \left[\frac{1}{2} + \sum_{n=1}^{N} \bigl(\cos(nx)\cos(ny) + \sin(nx)\sin(ny)\bigr)\right] dy.$$
By the cosine difference identity, the bracketed expression equals $D_N(x - y)$. Setting $t = x - y$ and using $2\pi$-periodicity of the integrand restores the interval $[-\pi, \pi]$. Finally, writing $2D_N(t) = \sum_{n=-N}^{N} e^{int}$ and summing the finite geometric series for $t \not\equiv 0 \pmod{2\pi}$ produces the closed form $\frac{\sin((N + \frac{1}{2})t)}{2\sin(t/2)}$. ∎
:::

## 2.3 Expansion of the Unit Square Wave

Consider the $2\pi$-periodic odd square wave defined on $(-\pi, \pi)$ by $f(x) = -1$ for $-\pi < x < 0$, $f(x) = +1$ for $0 < x < \pi$, and $f(0) = f(\pm\pi) = 0$. This function has jump discontinuities of height $2$ at $x = 0$ and $x = \pm\pi$.

> [!EXAMPLE] Example 2.1 · Expanding the Unit Square Wave
> **Step 1 (Odd symmetry).** Because $f$ is odd, Remark 2.1 gives $a_0 = 0$ and $a_n = 0$ for all $n \ge 1$.
>
> **Step 2 (Sine coefficients).** Using the evenness of $f(x)\sin(nx)$,
> $$b_n = \frac{2}{\pi} \int_{0}^{\pi} \sin(nx)\,dx = \frac{2}{n\pi}\bigl[\,1 - (-1)^n\,\bigr] = \begin{cases} \dfrac{4}{n\pi} & n \text{ odd} \\[4pt] 0 & n \text{ even} \end{cases}$$
>
> **Step 3 (Series and pointwise evaluation).** Retaining only odd harmonics $n = 2k - 1$ yields the partial sum
> $$S_{2K-1}(x) = \frac{4}{\pi} \sum_{k=1}^{K} \frac{\sin\bigl((2k - 1)x\bigr)}{2k - 1}.$$
> By Theorem 2.1, the series converges to the jump midpoint $0$ at $x = 0$ and to $1$ at $x = \pi/2$, recovering the classical Gregory–Leibniz formula $\frac{\pi}{4} = \sum_{k=0}^{\infty} \frac{(-1)^k}{2k + 1}$.

:::figure
[Vector plot over $[-\pi, \pi]$ comparing the dashed step-function square wave $f(x)$ against partial sums $S_3(x)$ (2 odd harmonics) and $S_{29}(x)$ (15 odd harmonics), annotating the Gibbs peak near $x = 0^+$ at $1.179$ (+8.95% of jump height).]

**Figure 2.1.** Increasing the partial sum from $S_3(x)$ to $S_{29}(x)$ compresses the ringing toward $x = 0$, while keeping the overshoot peak pinned near $1.179$. Source: computed numerically from Eq. (2.1); the limiting value equals $\frac{2}{\pi}\operatorname{Si}(\pi) \approx 1.17898$.
:::

## 2.4 Smoothness, Coefficient Decay, and the Gibbs Phenomenon

Pointwise convergence guarantees only that each fixed $x$ settles to its limit as $N \to \infty$; it does not prevent moving spikes from persisting near a discontinuity.[^3] The smoothness of $f$ directly governs how rapidly the Fourier coefficients decay and whether convergence is uniform across the circle [Source: Körner, §35].

[^3]: **Wilbraham–Gibbs constant.** First computed by Henry Wilbraham (1848) and independently popularized by J. Willard Gibbs (1899), the limiting peak satisfies $\frac{2}{\pi}\int_{0}^{\pi} \frac{\sin t}{t}\,dt \approx 1.17898$, overshooting a jump of height $2$ by $0.17898$ (8.95% of the jump).

> [!WARNING] Caution · Pointwise Convergence Does Not Remove the 8.95% Peak
> Even though $S_N f(x) \to f(x)$ at every fixed $x$ and $\|S_N f - f\|_{L^2} \to 0$, the supremum error near a jump discontinuity of height $J$ never drops below approximately $0.0895 \times J$ (~9%). Increasing $N$ merely compresses the overshoot lobe into a strip of width $O(1/N)$ adjacent to the jump.

Table 2.1 summarizes how regularity controls coefficient decay and determines whether Gibbs overshoot occurs.

| Function class | Coefficient decay | Pointwise | Uniform | Overshoot (% jump) |
|---|---|---|---|---:|
| Smooth periodic ($C^\infty$) | `O(n^-k)` for all $k$ | Everywhere to $f(x)$ | Yes (rapid) | 0.00% |
| Continuous piecewise-smooth ($C^0$, pw. $C^1$) | `O(1/n^2)` | Everywhere to $f(x)$ | Yes (Weierstrass M-test) | 0.00% |
| Jump discontinuity (pw. $C^1$, square wave) | `O(1/n)` | Midpoint at jumps | No (away from jumps only) | 8.95% |
| Gibbs limit ($S_N f$ near $x_0 \pm \pi/N$) | `O(1/n)` | Lobe shifts toward $x_0$ | No ($L^\infty$ error persists) | 8.95% |

*Table 2.1. Higher regularity accelerates coefficient decay and removes jump overshoot on $[-\pi, \pi]$. Source: Stein & Shakarchi (2003), Ch. 2; Katznelson (2004), Ch. I.*

To verify the Gibbs peak numerically, the short listing below evaluates $S_{299}(x)$ at $x = \pi / 300$ and reports the overshoot relative to the jump height ($J = 2$):

```python
import math

def square_wave_partial_sum(x: float, num_odd_terms: int) -> float:
    return (4.0 / math.pi) * sum(
        math.sin((2 * k - 1) * x) / (2 * k - 1)
        for k in range(1, num_odd_terms + 1)
    )

peak = square_wave_partial_sum(math.pi / 300.0, num_odd_terms=150)
print(f"Peak = {peak:.5f}, overshoot = {(peak - 1.0) / 2.0:.4%}")
# Peak = 1.17898, overshoot = 8.9490%
```

> [!SUMMARY] Chapter 2 Summary
> - Orthogonality of the trigonometric basis in Eqs. (2.1)–(2.3) isolates each Fourier coefficient independently, and even or odd symmetry eliminates half of the integrals.
> - By Theorem 2.1 and the convolution identity of Proposition 2.1, the partial sums of any piecewise continuously differentiable function converge to $f(x)$ at points of continuity and to the jump midpoint at discontinuities.
> - A jump discontinuity restricts coefficient decay to $O(1/n)$ and locks an 8.95% Gibbs overshoot in the $L^\infty$ norm; Section 2.5 removes this overshoot by replacing raw partial sums with Cesàro averages (the Fejér kernel).

### Exercises for Chapter 2

1. **Sawtooth wave.** Let $f(x) = x$ on $(-\pi, \pi)$ be extended $2\pi$-periodically to $\mathbb{R}$. Compute its Fourier coefficients and use Theorem 2.1 to determine the value to which the Fourier series converges at $x = \pi$.
2. **Triangle wave and $O(1/n^2)$ decay.** Compute the Fourier series of the continuous even function $g(x) = |x|$ on $[-\pi, \pi]$. Show that convergence is uniform on $\mathbb{R}$ and evaluate at $x = 0$ to deduce $\sum_{k=0}^{\infty} \frac{1}{(2k + 1)^2} = \frac{\pi^2}{8}$.
3. **Sign changes of the Dirichlet kernel.** Using Proposition 2.1, prove that $\frac{1}{\pi}\int_{-\pi}^{\pi} D_N(t)\,dt = 1$, and explain why the regions where $D_N(t) < 0$ permit $S_N f(x)$ to overshoot the range of $f$ (the Gibbs phenomenon).
