# Improper Integrals

$$\int_a^\infty f(x)dx = \lim_{b\rightarrow\infty}\int_a^b f(x)dx$$

## Type I vs Type II

> Type 1: Infinity is one of the bounds.  
> Type 2: Vertical asymptote w/in the interval of the integral.

e.g. $\int_1^\infty \frac 1 {x^2}dx$ is type 1, while $\int_0^1 \frac 1 {x^2}dx$ is type 2.

### Type 2

$$\int_A^B f(x)dx$$ 
$$=\int_A^V f(x)dx + \int_V^B f(x)dx$$
$$=\lim_{b\rightarrow V}\int_A^b f(x)dx + \lim_{a\rightarrow V} \int_a^B f(x)dx$$
$$\text{ where } f(x) \text { has vertical asymptote at } x = V \text{, which is on the interval } A \le x \le B $$


## P-Test

# Limits

## Operations

$$\lim_{x\rightarrow \infty}[f(x) + g(x)] = \lim_{x\rightarrow \infty}f(x) + \lim_{x\rightarrow \infty}g(x)$$

$$\lim_{x\rightarrow \infty}[f(x) - g(x)] = \lim_{x\rightarrow \infty}f(x) - \lim_{x\rightarrow \infty}g(x)$$

$$\lim_{x\rightarrow \infty}[f(x) \times g(x)] = \lim_{x\rightarrow \infty}f(x) \times \lim_{x\rightarrow \infty}g(x)$$

$$\lim_{x\rightarrow \infty}\frac {f(x)}{g(x)} = \frac{\lim_{x\rightarrow \infty} f(x)}{\lim_{x\rightarrow \infty} g(x)}$$

## This one is huge

$$\lim_{x\rightarrow \infty}f(g(x)) = f(\lim_{x\rightarrow \infty} g(x))$$ 

## Stuff w/ constants

$$\lim_{x\rightarrow \infty} c = c$$

$$\lim_{x\rightarrow \infty} [c \times f(x)] = c \times \lim_{x\rightarrow \infty} f(x)$$


## Infinity in the denominator

$$\frac c {\infty} \rightarrow 0$$

$$\therefore f(x) \rightarrow \infty \Rightarrow \lim_{x\rightarrow \infty} \frac c {f(x)} = 0$$



## Some specific stuff

$$\lim_{x\rightarrow \infty}\sqrt x = \infty$$
$$\lim_{x\rightarrow \infty} e^{f(x)} = e^{\lim_{x\rightarrow \infty} f(x)}$$
$$n^\infty \rightarrow \infty \text{ if } n \ne 0 \wedge n \ne 1$$

## Limits of Rational Functions

$f(x) = \frac {P(x)}{Q(x)}$ is a rational function if $P(x)$ and $Q(x)$ are both polynomials and $Q(x) \ne 0$. In other words, a rational function is a function w/ polynomials in both the numerator the denominator. In other words, **a rational function is a polynomial divided by a polynomial.**

The limit of a rational function can be one of three things. To find the limit of a rational function, **isolate the highest terms and then compare their powers**:

- $f(x) = \frac {P(x)}{Q(x)}  \rightarrow \frac{ax^n}{bx^d}$
    - $n < d \Rightarrow \lim = 0$
    - $n = d \Rightarrow \lim = \frac a b$
    - $n > d \Rightarrow \lim \text{diverges}$

<!-- $$n < d \Rightarrow \lim_{x \rightarrow \infty} \frac{ax^n + \cdots}{bx^d + \cdots} = 0$$
$$n = d \Rightarrow \lim_{x \rightarrow \infty} \frac{ax^n + \cdots}{bx^d + \cdots} = \frac a b$$
$$n > d \Rightarrow \lim_{x \rightarrow \infty} \frac{ax^n + \cdots}{bx^d + \cdots} =  \infty \text{ or } -\infty$$ -->

## L'Hospital's Rule

> $$\texttt{L'HOSPITAL'S RULE}$$
> $$\text{IF } \lim_{x\rightarrow\infty} \frac {f(x)}{g(x)} = \frac \infty \infty \text{ or } \frac 0 0$$
> $$\text{THEN } \lim_{x\rightarrow\infty} \frac {f(x)}{g(x)} = \lim_{x\rightarrow\infty} \frac{f'(x)}{g'(x)}$$

(I think technically it's $\lim_{x\rightarrow c} \frac {f(x)}{g(x)}$, not just $\lim_{x\rightarrow \infty}$ ... but I think we'll always be working w/ limits to infinity in this class.)

### Indeterminate Forms

> Whenever you find a limit and it comes out in an **indetermiante form**, use L'Hospital's rule. (You have to get it into the form of $\frac \infty \infty$ or $\frac 0 0$ first tho.)

List of indeterminate forms:

- $\frac \infty \infty$
- $\frac 0 0$
- $\infty - \infty$
    - Remember: $\infty - \infty \ne 0$
- $0^\infty$
- $1^\infty$
- $\infty^0$
- $0^0$
- $\infty \times 0$

Remember that **these are *forms*, not exact quantities**. e.g. $0^0$: exactly zero to the power of exactly zero is just one. But if $f(x) \rightarrow 0$ and $g(x) \rightarrow 0$ then the limit of $f(x)^{g(x)}$, which is represented as $0^0$, is indeterminate. (e.g. $\lim (e^{-x})^x$)

These are NOT indeterminates (but are commonly mistaken to be):

- $\infty^\infty = \infty$
- $\infty \times \infty = \infty$

<!-- - e.g. $1 ^ \infty$ does not literally mean the number one raised to infinity (anything raised to one is one), but rather some quantity approaching (but never reaching) one, raised to infinity. (e.g. $\lim (1+ \frac 1 x)^x$) --> 

### Indeterminate Forms

# Series 

$$\textsf{Sequence: } a_n = a_1, a_2, a_3, a_4, \cdots $$
$$\textsf{Partial sum: } S_N = \sum_{n=1}^{N}a_n$$
$$\textsf{Series: } S_\infty = \sum_{n=1}^{\infty} a_n$$
$$S_\infty = \lim_{N\rightarrow\infty}S_N=\lim_{N\rightarrow\infty}\sum_{n=1}^N a_n$$

- Partial sum: "Running total"
- Series: "Completed total"

## Tests

> **When answering whether a series converges or diverges, you MUST cite the test by which you came to that conclusion.** ("e.g. the series diverges by the integral test")

### Divergence Test

> $$\texttt{DIVERGENCE TEST}$$
> $$\lim_{n\rightarrow\infty}a_n \ne 0 \Rightarrow \lim_{N\rightarrow\infty}S_N \text{ diverges}$$
> <div style="text-align: center;">"A series never converges if its sequence doesn't converge to zero."</div>

**The converse is NOT true.** IE $\lim a_n = 0$ does NOT mean $\lim S_N$ converges. (It still matters *how fast* $a_n$ approahces 0.)

The divergence test doesn't tell that a series will converge, it **tells you whether a series *can* converge**.

### Geometric Series Test

> $$\texttt{GEOMETRIC SERIES TEST}$$
> $$S_N = \sum_{n=i}^N a \cdot r^n$$
> $$|r| \ge 1 \Rightarrow S_\infty \text{ diverges}$$
> $$|r| \lt 1 \Rightarrow S_\infty = \frac{a_i}{1-r}

**The geometric series test is the ONLY test that gives you the exact value of $S_\infty$ when it converges.**

### P-Test

> $$\texttt{P-TEST FOR SERIES}$$
> $$S_N = \sum_{n=i}^N \frac 1 {n^p}$$
> $$p > 1 \Rightarrow S_\infty \text{ conv}$$
> $$p \le 1 \Rightarrow S_\infty \text{ div}$$

The p-test is derived from the p-test for improper integrals by way of the integral test (see below).

### Integral Test

The integral test just compares a series with its sister function ($f(x)$ where $a_n = f(n)$).

> $$\texttt{INTEGRAL TEST}$$
> $$a_n = f(n)$$
> $$\int_1^\infty f(x)dx \text{ div} \Rightarrow \sum_{n=1}^\infty a_n \text{ div}$$
> $$\int_1^\infty f(x)dx \text{ conv} \Rightarrow \sum_{n=1}^\infty a_n \text{ conv}$$
> <div style="text-align: center;">"A series matches the convergence/divergence behavior of its corresponding integral."</div>

<br>

CONDITIONS FOR INTEGRAL TEST:

- $a_n = f(n)$
  - ($a_n$ and $f(x)$ have the same formula)
- $\lim_{x\rightarrow\infty}f'(x) < 0$
  - $f'(x)$ is (eventually) always decreasing.
  - (for the functions we'll look at in class, **this will always be true**.)

Note that it is only the convergence/divergence *behavior* that is equivalent between the series and the integral. **They are not equal.** They do not necessarily share the same value. While the series and the integral may both converge, that doesn't mean they converge to the same point.

$$\int_1^\infty f(x)dx \ne \sum_{n=1}^\infty a_n$$

**The Integral Test says *whether* a series will converge based on its integral. It does NOT say *what value* a series will converge to.**

## Approximating Values for Converging Series

$$\sum_{n=1}^\infty a_n = a_1 + a_2 + a_3 + \sum_{n=4}^\infty a_n$$
$$= S_3 + \sum_{n=4}^\infty a_n$$
$$=S_3 + R_3$$

<br>


> $$R_N = S_\infty - S_N$$
> $$R_N \le \int_N^\infty f(x)dx$$

$$S_N \le S_\infty \le S_N + \int_N^\infty f(x)dx$$


## Telescoping Series

In a telescoping series, terms of the sequence cancel out. So you can "collapse" the sequence to its end terms, similar to how you can collapse a pirate telescope. (Hence the name, telescoping series.) 

> **To find the limit of a telescoping series, find what the partial sum simplifies to, then take the limit of that.**
> $$S_\infty = \lim_{N\rightarrow\infty}S_N$$


### When to look for telescoping series

There is no formula or exact science to determing whether something is a telescoping series. **You just have to calculate the first few terms and see if stuff starts cancelling**. Lacey (my TA) recommend you **calculate out to at least eight terms**, iirc.

> You have to brute force calculate the terms in a series to see if it's a telescoping series.

Sometimes it's hard to see if something is a telescoping series. Notice that the series in the example below could simplified to a single term ($\frac 1 {n^2+n}$), but then it's not clear that it's a telescoping series. Generally, it's harder to identify a telescoping series when the sequence is simplified. So **you may have to decondense a sequence** to be able to identify that its series is telescoping.

With that said, there are two places you should really look out for telescoping series (at least for this class): Partial fractions and logarithms.

> Look out for telescoping series in these instances:
> 
> - Series with partial fractions.
> - Series with logarithms.


### Simple example

$$\sum_{n=1}^{N} \bigg(\frac 1 n - \frac 1 {n+1}\bigg)$$
$$= \bigg(\frac 1 1 - \frac 1 {1+1}\bigg) + \bigg(\frac 1 2 - \frac 1 {2+1}\bigg) + \bigg(\frac 1 3 - \frac 1 {3+1} \bigg) + \cdots + \bigg(\frac 1 {N-1} - \frac 1 N \bigg) + \bigg(\frac 1 N - \frac 1 {N+1}\bigg)$$
$$= \bigg(1 - \frac 1 2 \bigg) +\bigg(\frac 1 2 - \frac 1 3 \bigg) + \bigg(\frac 1 3 - \frac 1 4 \bigg) + \cdots + \bigg(\frac 1 {N-1} - \frac 1 N \bigg) + \bigg(\frac 1 N - \frac 1 {N+1}\bigg)$$
$$= 1 - \frac 1 2  +\frac 1 2 - \frac 1 3  + \frac 1 3 - \frac 1 4  + \cdots + \frac 1 {N-1} - \frac 1 N  + \frac 1 N - \frac 1 {N+1}$$
$$=1-\frac 1 {N+1}$$
$$\therefore \lim_{N\rightarrow\infty}\sum_{n=i}^N a_n = \lim_{N\rightarrow\infty} 1 - \frac 1 {N+1} = 1$$
$$\therefore \sum_{n=i}^\infty a_n \text{ converges to }1$$