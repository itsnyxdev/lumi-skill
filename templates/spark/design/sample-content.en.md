---
template: spark
lang: en
dir: ltr
sheet: "01"
title: "Classical Mechanics: Kinematics, Newton's Laws, and Work–Energy"
subtitle: "Quick revision and formula sheet covering Units 1–3 for exams and problem solving"
meta:
  subject: "Introductory Physics I & STEM Exam Prep"
  units: "Units 1–3 (Kinematics, Dynamics, Work & Energy)"
  level: "High School, Entrance Exams & First-Year University"
conventions: "All relations use SI units; gravitational acceleration g = 9.8 m/s²; positive axes follow the free-body diagram of each problem."
---

# Classical Mechanics: Kinematics, Newton's Laws, and Work–Energy

*Introductory Physics I & STEM Exam Prep · Units 1–3 · Revision Sheet 01*<br>
**Base conventions:** All relations use SI units; $g = 9.8\text{ m/s}^2$, and positive coordinate axes are chosen from each problem's free-body diagram.

---

## 01 Linear Kinematics

Kinematics describes motion without reference to the forces that cause it. Velocity and acceleration are vectors; in one-dimensional motion, their signs specify direction [Source: Halliday & Resnick, Ch. 2].

> [!FORMULA] Formulas 1.1–1.4 · Constant-Acceleration Equations
> - **(1.1)** $v = v_0 + at$ — missing variable: displacement $\Delta x$
> - **(1.2)** $\Delta x = v_0 t + \tfrac{1}{2}at^2$ — missing variable: final velocity $v$
> - **(1.3)** $v^2 - v_0^2 = 2a\Delta x$ — missing variable: time $t$
> - **(1.4)** $\Delta x = \tfrac{1}{2}(v_0 + v)\,t$ — missing variable: acceleration $a$
>
> **Valid when:** Straight-line motion with ==constant acceleration== ($a = \text{const}$). For free fall in vacuum, $a = -g$ (taking $+y$ upward).<br>
> **SI units:** displacement $\Delta x\ (\text{m})$, initial & final velocity $v_0, v\ (\text{m/s})$, acceleration $a\ (\text{m/s}^2)$, time $t\ (\text{s})$.

| Graph | Slope of tangent | Area under curve | Uniform motion ($a = 0$) | Constant acceleration ($a \ne 0$) |
|---|---|---|---|---|
| Position–time ($x\text{–}t$) | Instantaneous velocity $v$ | No direct physical use | Straight line (slope $v$) | Parabola |
| Velocity–time ($v\text{–}t$) | Instantaneous acceleration $a$ | Displacement $\Delta x$ | Horizontal line | Straight line (slope $a$) |
| Acceleration–time ($a\text{–}t$) | Jerk ($da/dt$) | Change in velocity $\Delta v$ | Lies on time axis | Horizontal line |

*Table 1.1. Geometric interpretation of 1D motion graphs. Area below the time axis carries a negative sign.*

> [!WARNING] Exam Trap · Displacement ($\Delta x$) Is Not Distance Traveled ($d$)
> Whenever velocity changes sign during the interval ($v = 0$ at a turning point), equations (1.2)–(1.4) return **net displacement**, not total distance. To find total distance, split the interval at $v = 0$ and sum the absolute displacements of each leg. If acceleration varies with time or position, all four equations (1.1–1.4) are invalid.

---

## 02 Newton's Laws and Common Forces

Dynamics links a body's acceleration to the net external force acting on it. Every dynamics problem starts with an isolated free-body diagram (FBD) and axes aligned with the direction of acceleration.

> [!NOTE] Newton's Laws and Inertial Reference Frames
> Newton's second law ($\sum \vec{F} = m\vec{a}$) holds only in an ==inertial (non-accelerating) reference frame==. Third-law action–reaction pairs ($\vec{F}_{AB} = -\vec{F}_{BA}$) always act on **two different bodies** and therefore never cancel each other inside a single body's free-body diagram [Source: Halliday & Resnick, Ch. 5].

> [!FORMULA] Formulas 2.1–2.5 · Equation of Motion and Common Forces
> - **(2.1)** $\sum \vec{F} = m\vec{a}$ — vector equation of motion; write separately along each axis
> - **(2.2)** $f_s \le \mu_s N$ — static friction; equality holds only at impending slip ($f_{s,\max} = \mu_s N$)
> - **(2.3)** $f_k = \mu_k N$ — kinetic friction; opposes relative sliding, typically $\mu_k < \mu_s$
> - **(2.4)** $F_{\text{spring}} = -kx$ — elastic restoring force (Hooke's law, within elastic limit)
> - **(2.5)** $a_c = \dfrac{v^2}{r}, \quad \sum F_r = m\dfrac{v^2}{r}$ — centripetal acceleration and radial force on radius $r$
>
> **Valid when:** Constant mass $m$ and non-relativistic speeds ($v \ll c$).<br>
> **SI units:** forces $F, N, f\ (\text{N} = \text{kg}\cdot\text{m/s}^2)$, mass $m\ (\text{kg})$, friction coefficients $\mu_s, \mu_k$ (dimensionless), spring constant $k\ (\text{N/m})$, radius $r\ (\text{m})$.

:::figure
[Vector free-body diagram (FBD) of a block of mass $m$ on a rough inclined plane at angle $\theta$ to the horizontal: $+x$ axis pointing down-slope parallel to the plane, $+y$ axis perpendicular and outward. Vectors shown: weight $mg$ straight down, decomposed into $mg\sin\theta$ along $+x$ and $mg\cos\theta$ along $-y$; normal force $N$ along $+y$; friction force $f$ along $-x$ opposing downward slip. Beside the diagram, display the two axis equations: $\sum F_y = N - mg\cos\theta = 0$ and $\sum F_x = mg\sin\theta - f = ma$.]

**Figure 2.1.** Free-body diagram of a block on a rough incline at angle $\theta$. Aligning the $x$-axis with the slope sets $a_y = 0$ and immediately yields $N = mg\cos\theta$.
:::

> [!WARNING] Exam Trap · $N$ Is Not Always $mg$, and $f_s$ Is Not Always $\mu_s N$
> On an incline or under an angled pull, always solve for the normal force $N$ from $\sum F_y = 0$ rather than assuming $N = mg$. Likewise, while a body remains at rest under a parallel force smaller than $\mu_s N$, static friction equals the applied parallel force—not the maximum threshold $\mu_s N$.

---

## 03 Work, Energy, and Power

Energy methods relate speed directly to position using scalar quantities, making them far faster than acceleration equations on curved paths or whenever force direction changes continuously [Source: Serway & Jewett, Ch. 7–8].

> [!FORMULA] Formulas 3.1–3.6 · Work, Mechanical Energy, and Power
> - **(3.1)** $W = F\,\Delta x \cos\theta$ — work by a constant force $F$ at angle $\theta$ to displacement $\Delta x$
> - **(3.2)** $K = \tfrac{1}{2}mv^2$ — translational kinetic energy (always non-negative)
> - **(3.3)** $U_g = mgh, \quad U_s = \tfrac{1}{2}kx^2$ — gravitational (near Earth's surface) and elastic potential energy
> - **(3.4)** $W_{\text{net}} = \Delta K = K_2 - K_1$ — work–kinetic energy theorem (valid for all forces)
> - **(3.5)** $K_1 + U_1 + W_{\text{nc}} = K_2 + U_2$ — mechanical energy balance with non-conservative work $W_{\text{nc}}$
> - **(3.6)** $P_{\text{avg}} = \dfrac{W}{\Delta t}, \quad P = \vec{F}\cdot\vec{v} = Fv\cos\theta$ — average and instantaneous power
>
> **Valid when:** (3.1) requires constant force; for variable force use $W = \int_{x_1}^{x_2} F_x\,dx$. When $W_{\text{nc}} = 0$, mechanical energy $E = K + U$ is conserved.<br>
> **SI units:** work & energy $W, K, U\ (\text{J} = \text{N}\cdot\text{m})$, height $h\ (\text{m})$, power $P\ (\text{W} = \text{J/s})$.

| Force class | Common examples | Path dependence | Potential energy | Effect on mechanical energy $E = K + U$ |
|---|---|---|---|---|
| Conservative | Gravity, ideal spring | Path-independent (endpoints only) | Well-defined ($U_g, U_s$) | Conserves $E$ ($\Delta E = 0$) |
| Dissipative non-conservative | Kinetic friction, air drag | Depends on path length | None | $W_{\text{nc}} < 0$ (reduces $E$, heats surroundings) |
| External / constraint | Applied pull, normal force $N$ | Path-dependent ($W = 0$ for fixed $N$) | None | Positive, negative, or zero by direction |

*Table 3.1. Classification of conservative and non-conservative forces for rapid conservation checks.*

> [!TIP] Formula Selector · Force Method or Energy Method?
> - If the problem asks for **time $t$** or **acceleration $a$** → use a free-body diagram, Newton's second law (2.1), and kinematics (1.1–1.4).
> - If the problem asks for **speed $v$** given **height $h$**, **path length $L$**, or **spring compression $x$** (especially on curved tracks) → jump straight to the energy balance (3.5) and skip finding acceleration.

---

## 04 Worked Micro-Check

This three-step check shows how to pair a free-body diagram (Section 02) with the mechanical energy balance (Section 03) at exam speed, closing with a unit check.

> [!EXAMPLE] Worked Micro-Check · Sliding Down a Rough Incline
> A $m = 4.0\text{ kg}$ block is released from rest ($v_0 = 0$) at the top of a rough incline of length $L = 5.0\text{ m}$, angle $\theta = 30^\circ$, and kinetic friction coefficient $\mu_k = 0.20$ ($g = 9.8\text{ m/s}^2$). Find its speed at the bottom.
>
> **Step 1 (Normal force and friction, Fig. 2.1 & 2.3).** Along the perpendicular axis:
> $$N = mg\cos 30^\circ = 4.0 \times 9.8 \times 0.8660 \approx 33.95\text{ N}, \qquad f_k = \mu_k N = 0.20 \times 33.95 \approx 6.79\text{ N}.$$
>
> **Step 2 (Energy balance, Eq. 3.5).** Taking $y = 0$ at the bottom ($h = L\sin 30^\circ = 2.5\text{ m}$) with friction work $W_{\text{nc}} = -f_k L$:
> $$K_2 = U_1 + W_{\text{nc}} = mgh - f_k L = (4.0)(9.8)(2.5) - (6.79)(5.0) = 98.0 - 33.95 = 64.05\text{ J}.$$
>
> **Step 3 (Final speed and unit check).** From $K_2 = \tfrac{1}{2}mv^2$:
> $$v = \sqrt{\frac{2K_2}{m}} = \sqrt{\frac{2 \times 64.05}{4.0}} = \sqrt{32.025} \approx 5.66\text{ m/s}.$$
> *Sanity check:* $\sqrt{\text{J/kg}} = \text{m/s}$, and the symbolic form $v = \sqrt{2gL(\sin\theta - \mu_k\cos\theta)}$ confirms independence of mass $m$.

To cross-check the final speed numerically between the energy balance and Newton's second law:

```python
import math
g, L, theta, mu_k = 9.8, 5.0, math.radians(30), 0.20
v_energy = math.sqrt(2 * g * L * (math.sin(theta) - mu_k * math.cos(theta)))
a_newton = g * (math.sin(theta) - mu_k * math.cos(theta))
v_newton = math.sqrt(2 * a_newton * L)
# v_energy = 5.659 m/s | v_newton = 5.659 m/s (matches 5.66 m/s)
```

---

## 05 60-Second Recap and Rapid Self-Check

> [!SUMMARY] 60-Second Pre-Exam Recap
> - Before plugging into (1.1)–(1.4), verify that acceleration is truly constant; on curved tracks or with springs, switch to the energy balance (3.5).
> - In every dynamics problem, draw the free-body diagram first and solve for $N$ from perpendicular equilibrium before touching friction.
> - For static friction, always compare the applied parallel force against $f_{s,\max} = \mu_s N$; equality holds only at the threshold of slip.
> - Spend five seconds at the end checking SI units and one limiting case (such as $\mu_k = 0$ or $\theta = 0^\circ$).

### Rapid Self-Check (Under 3 Minutes)

1. A car decelerates uniformly from $20\text{ m/s}$ to rest over $50\text{ m}$, and time is not given. Which kinematic equation gives $a$ directly, and what is its value?
2. A $5.0\text{ kg}$ crate rests on a horizontal floor with $\mu_s = 0.40$ ($g = 9.8\text{ m/s}^2$). A horizontal force of $12\text{ N}$ pushes on it. What is the magnitude of the friction force?
3. A bead slides from rest down a frictionless curved wire of vertical drop $h = 1.8\text{ m}$. Why is $v^2 - v_0^2 = 2a\Delta x$ invalid here, and what is the speed at the bottom?

**Quick Check Key:**<br>
**1.** Time-independent equation (1.3) → $a = \dfrac{0 - 20^2}{2 \times 50} = -4.0\text{ m/s}^2$.<br>
**2.** $f_{s,\max} = \mu_s mg = 0.40 \times 49 = 19.6\text{ N} > 12\text{ N}$; the crate stays at rest, so $f_s = 12\text{ N}$ (not $19.6\text{ N}$).<br>
**3.** Acceleration changes in both magnitude and direction along the curve; energy conservation (3.5) gives $v = \sqrt{2gh} = \sqrt{35.28} \approx 5.94\text{ m/s}$.
