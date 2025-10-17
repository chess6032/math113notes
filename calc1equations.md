# Derivatives

## Rules

> $$ \texttt{POWER RULE} $$
> $$ \frac d{dx} \space a x^n = \frac a n x^{n-1} $$

> $$ \texttt{CHAIN RULE} $$
> $$ \frac {dy}{dx} = \frac {dy}{du} \times \frac{du}{dx} $$
> $$ (f \circ g)'(x) = f'(g(x)) \times g'(x)$$ 

> $$ \texttt{PRODUCT RULE} $$
> $$ \text{let } ab = y \longrightarrow \frac {dy}{dx} = a(\frac{db}{dx}) + b(\frac{da}{dx}) $$

> $$ \texttt{QUOTIENT RULE} $$
> $$ \text{let } \frac a b = y \longrightarrow \frac {dy}{dx} = \frac{ b(\frac{da}{dx}) - a(\frac{db}{dx}) }{b^2} $$

## Special derivatives

<div style="display: table; margin: 0 auto;">

| $f(x)$      | $f'(x)$ |
| ------      | ------- |
|$e^x$        | $e^x$ |
|$\ln x$      | $\frac1x$|$x\ln x - x$ |
| $\sin x$    | $\cos x$ |
| $\cos x$    | $-\sin x$ |
| $\tan x$    | $\sec^2 x$ |
| $\sec x$    | $\sec x \tan x$ |
| $\csc x$    | $-\csc x \cot x$ |
| $\cot x$    | $-\csc^2 x$ |
| $\tan^2x$   | $2\sec^2x \tan x$ |
| $\sec^2x$   | $2\sec^2x \tan x$ |
| $\arctan x$ | $\frac{1}{x^2 + 1}$ |
| $\arcsin x$ | $\frac{1}{\sqrt{1-x^2}}$ |
| $\arccos x$ | $-\frac{1}{\sqrt{1-x^2}}$ |

</div>

# Anti-derivatives

## Rules

> $$ \texttt{POWER RULE} $$
> $$ \int a x^n \space dx = \frac {a} {n+1} x^{n+1} + C $$  

> $$ \texttt{SUBSTITUTION RULE} $$
> $$ \text{let } u = g(x) \longrightarrow \int_a^b f(g(x)) \space g'(x) \space dx = \int_{g(a)}^{g(b)} f(u)du$$

## Special anti-derivatives

<div style="display: table; margin: 0 auto;">

| $f(x)$      | $\int f(x) \space dx$ |  
| ------      | --------------------- |  
| $e^x$       | $e^x$ |
| $\ln x$     | $x(\ln x) - x$ |
| $\frac1x$   | $\ln x$ |
| $a^x$       | $\frac {a^x}{\ln a}$ |
| $\sin x$ | $-\cos x$ |
| $\cos x$ | $\sin x$ |
| $\tan x$ | $\ln \vert \sec x \space \vert$ |
| $\sec x$ | $\ln \vert \sec x + \tan x \space\vert$ |
| $\sec^2 x$ | $\tan x$ |
| $\sec x \tan x$ | $\sec x$ |
| $\frac{1}{x^2 + 1}$ | $\arctan x$ |
| $\frac{1}{\sqrt{1-x^2}}$ | $\arcsin x$ |
| $-\frac{1}{\sqrt{1-x^2}}$ | $\arccos x$ |

</div>

<div style="text-align: center;"> 

> **DON'T FORGET $\boldsymbol{+C}$!!**

</div>

# Logarithms

$$ b^{\log_b(a)} = a $$
$$ e^{\ln a} = a $$

$$ \frac {\log_n (\frac a b)} {\log_n c} = \log_c(\frac a b)$$

# Trig

## Unit circle values

| deg   | rad           | ${\sin}$   | ${\cos}$ | ${\tan}$ |
| ---   | ---           | ---   | --- | --- |
| $0$   | $0$           | $0$   | $1$ | $0$ | 
| $30$  | $\frac \pi 6$ | $\frac 1 2$ | $\frac {\sqrt{3}} 2$| $\frac {\sqrt 3} 3$|
| $45$  | $\frac \pi 4$ | $\frac {\sqrt 2} 2$ | $\frac {\sqrt 2} 2$ | $1$ |
| $60$  | $\frac \pi 3$ | $\frac {\sqrt 3} 2$ | $\frac 1  2$ | $\sqrt 3$ |
| $90$  | $\frac \pi 2$ | $1$ | $0$  | $\text{undef}$ |
<!-- | $180$ | $\pi$         | $0$ | $-1$ | $0$ | -->

Remember:  

- $\frac {\sqrt 2}{2} = \frac 1 {\sqrt 2}$  
- $\frac {\sqrt 3}{3} = \frac 1 {\sqrt 3}$  

## Identities

| | |
| - | - |
| $\tan \theta$ | $\frac{\sin \theta}{\cos \theta}$ |  
| $\sec \theta$ | $\frac 1 {\cos \theta}$ |  
| $\csc \theta$ | $\frac 1 {\sin \theta}$ |  
| $\cot \theta$ | $\frac 1 {\tan \theta}$ |  