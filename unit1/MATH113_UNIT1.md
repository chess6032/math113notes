# Calc 1 Stuff

## Solving Derivatives

$$ \texttt{POWER RULE} $$
$$ \frac d{dx} \space a x^n = \frac a n x^{n-1} $$

<br>

$$ \texttt{CHAIN RULE} $$
$$ \frac {dy}{dx} = \frac {dy}{du} \times \frac{du}{dx} $$
$$ (f \circ g)'(x) = f'(g(x)) \times g'(x)$$ 

<br>

$$ \texttt{PRODUCT RULE} $$
$$ \text{let } ab = y \Longrightarrow \frac {dy}{dx} = a(\frac{db}{dx}) + b(\frac{da}{dx}) $$
$$ y = uv \Rarr y' = uv' + vu'$$

<br>

$$ \texttt{QUOTIENT RULE} $$
$$ \text{let } \frac a b = y \longrightarrow \frac {dy}{dx} = \frac{ b(\frac{da}{dx}) - a(\frac{db}{dx}) }{b^2} $$

## Solving Integrals

$$ \texttt{POWER RULE} $$
$$ \int a x^n \space dx = \frac {a} {n+1} x^{n+1} + C $$  

<br>

$$ \texttt{U-SUBSTITUTION} $$
$$ \text{let } u = g(x) \longrightarrow \int_a^b f(g(x)) \space g'(x) \space dx = \int_{g(a)}^{g(b)} f(u)du$$

## Special Derivatives

<h3 style="text-align:center"> Basic stuff </h3>

<center>

| $f(x)$   | $f'(x)$ |
| ------   | ------- |
|$e^x$     | $e^x$ |
|$\ln x$   | $\frac1x$|$x\ln x - x$ |
| $\sin x$ | $\cos x$ |
| $\cos x$ | $-\sin x$ |
| $\tan x$ | $\sec^2 x$ |
| $\sec x$ | $\sec x \tan x$ |

</center>

<h3 style="text-align:center"> Harder stuff </h3>

<center>

> | $f(x)$      | $f'(x)$ |
> | ------      | ------- |
> | $\arctan x$ | $\frac{1}{x^2 + 1}$ |
> | $\arcsin x$ | $\frac{1}{\sqrt{1-x^2}}$ |
> | $\arccos x$ | $-\frac{1}{\sqrt{1-x^2}}$ |
> | $\cosh x$    | $\sinh x$ |
> | $\sinh x$    | $\cosh x$ |

</center>

## Special Integrals

| $f(x)$      | $\int f(x) \space dx$ |  
| ------      | --------------------- |  
| $e^x$       | $e^x$ |
| $\ln x$     | $x(\ln x) - x$ |
| $\frac1x$   | $\ln x$ |
| $a^x$       | $\frac {a^x}{\ln a}$ |
| $\sin x$ | $-\cos x$ |
| $\cos x$ | $\sin x$ |

# Applications of Derivatives

## Volumes

- DISC & WASHER: 
    - $\pi r^2 h$
    - $\pi (R^2 - r^2) h$
    - Squished by HEIGHT.
    - Revolution axis is SAME as integration axis.
- CYLINDRICAL SHELL: 
    - $lwh = (2\pi r)wh$
    - Squished by THICKNESS.
    - Revolution axis is PERPENDICULAR to integration axis.

## Work

- $W = Fd$
- The unit for work is J ("joules") for standard units or ft-lbs ("foot-pounds") for customary units. 

### Pumping liquid out of tanks

> $$ W = Fd $$
> $$ F = ma $$
> $$ m = V\rho $$
> $$ a = g = 9.8 \text{ m/s}^2 \text{ or } 32 \text{ ft/s}^2$$

- $\rho$ = "density". It will always be given to you.
- If you're given lbs, DON'T INCLUDE GRAVITY in the work formula. Pounds are a unit of force and thus already include gravity. 
- If for whatever reason the distance the liquid has to travel isn't the same as the height of the tank (e.g. there's a pipe or the tank isn't completely full), then include that extra distance in the formula for work but DON'T include it in the BOUNDS of the integral. 

### Ropes

$$ W = \int \Big( (\text{force on a segment}) \times (\text{distance it moves}) \Big)dy $$
$$ dF = (\text{weight per foot (or meter)}) \times (\text{segement length}) $$
$$ \text{segment length} = dy $$


- $dy$ POPS UP FROM THE FORCE!!!
    - Because you're looking at ropes of $dy$ length.

### Springs

> $$ \texttt{Hooke's Law} $$
> $$ F = kx $$
> $$ x = \text{distance stretched BEYOND NATURAL LENGTH} $$
> $$ k = \text{spring constant (different for each spring)} $$

### Units

## Mean Value Theorem

If $f(x)$ is continuous across $[a,b]$, then within $a \leq x \leq b$ there must exist at least one $x=c$ value where $f(c)=\bar f$.

> $$ \texttt{MEAN VALUE THEOREM} $$
> $$ \bar f = \frac 1 {b-a} \int_a^b f(x)dx$$

To find values of $c$ where $f(c) = \bar f$, solve for $f(x) = \bar f$, i.e $f(x) = \frac 1 {b-a} \int_b^a f(x)dx$.

To draw a rectangle with the same area as $\bar f$, draw a rectangle that stretches from $a$ to $b$ and whose height is $\bar f$. (The top of this rectangle should intersect with $f$ at $x=c$.)

## Economics (Lorenz Curve)

Fuck I don't remember this.

# Integration Techniques

## Integration by Parts

> $$ \texttt{INTEGRATION BY PARTS} $$
> $$\int u dv = uv - \int v du $$
> <div style="text-align: center;"> "Ultra-Violet Valentine's Dress-Up"</div>

## Powers of Trigs

> $$ sin^2\theta + cos^2\theta = 1 $$
> $$ cos^2\theta = \frac{1 + cos2\theta}2 $$
> $$ sin^2\theta = \frac{1 - cos2\theta}2 $$
 
> $$ 1 + tan^2\theta = sec^2\theta $$
> $$ \frac d {dx} tanx = sec^2x$$
> $$ \frac d {dx} secx = tanx \space secx $$

$1 + tan^2 = sec^2$ is just $sin^2 + cos^2 = 1$ rewritten:  
$sin^2 + cos^2 = 1$
$\Rarr \frac{sin^2}{cos^2} + \frac{cos^2}{cos^2} = \frac 1 {cos^2}$
$\Rarr tan^2 + 1 = sec^2$

> 

## Partial Fraction Decomposition

$$\frac 1 {(x + a)(x + b)} = \frac A {x+a} + \frac B {x+b} $$
$$ \Rarr 1 = A(x+b) + B(x+b)$$

<br>

$$ \frac 1 {(x+a)(x+b)^2} = \frac A {x+a} + \frac B {x+b} + \frac C {(x+b)^2}$$

# Approximations (7.7)

> $$ \texttt{TRAPEZOID METHOD} $$
> $$ \sum = \Delta x \Big (\frac {y_0} 2 + y_1 + ... + y_{n-1} + \frac{y_n}2 \Big) $$
> <div style="text-align: center">Sum the y-values, remembering to halve the first & last, then multiply by Δx</div>


> $$ \texttt{SIMPSON'S METHOD} $$
> $$ \sum = \frac{\Delta x }3 \Big( y_0 + 4y_1 + 2y_2 + ... + 2y_{n-2} + 4y_{n-1} + y_n \Big) $$
> <div style="text-align: center">Take the y-values. If you let the first be y<sub>0</sub>, then multiply all the odd ones by 4 and the even ones by 2 (but leave the first and last alone). Sum these values together, then multiply by (Δx/3).</div>

## Margin of error

$$ | \text{error of } T_n| \le \frac{K(b-a)^3}{12n^2}$$
> $$K = \max(|f''(a)|, |f''(b)|)$$
><div style="text-align: center">(You have to memorize this!!!)</div>

- $K$ is the maximum magnitude of $f''(x)$ (i.e. the maximum value of $|f''(x)|$) across the interval $[a,b]$. However, Dr. Jones will only ever give us strictly increasing or decreasing functions, so that maximum will be either at $x=a$ or $x=b$.
    - (This is why I've written $K$ as the maximum between $|f(a)|$ and $|f(b)|$ above.)
    - The final is written by the math department though, not just Dr. Jones. 