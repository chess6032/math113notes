<style>
.c {
    text-align: center;
}

p {
    text-align: center;
}

.bqhead {
    /* font-family: serif; */
    font-size: 150%;
    font-weight: bold;
    text-decoration: underline;
}

</style>

# SA & Arclengths

## Lengths of Curves

<!-- > $$\texttt{ARCLENGTH}$$ -->
> <p class="bqhead">Arclength</p>
> 
> $$\text{ length of } f(x) \text{ along } a \le x \le b$$
> $$ L = \int_a^b \sqrt{(dx)^2+(dy)^2}$$
> Factor out $dx$ or $dy$ depending on which axis you're integrating with respect to.


With respect to $x$:

<!-- $$ L = \int_a^b \sqrt{1+\Big(\frac{dy}{dx}\Big)^2}dx$$ -->
$$ L = \int_a^b \sqrt{1+\big(y'\big)^2}dx$$

With respect to $y$:

$$ L = \int_a^b \sqrt{\big(x'\big)^2 + 1} \space dy$$

Remember that, when approximating, **arclength is always an *underestimate* approximation**. 

## Surface Area of Solids of Revolution

<!-- > $$\texttt{SURFACE AREA}$$ -->
> <p class="bqhead">Surface Area</p>
> 
> $$dSA = 2\pi r \times dL$$
> $$=2\pi r \sqrt{(dx)^2 + (dy)^2}$$
> $$SA = \int_a^b 2\pi r\sqrt{(dx)^2 + (dy)^2}$$
> $r$ will either be $x$ or $y$.  
<!-- > $$SA = 2\pi r\int_a^b \sqrt{(dx)^2 + (dy)^2}$$ -->

It is always your choice whether to set up the integral in terms of $x$ or in terms of $y$. (You are not bound to one or the other the same way you are with volume).

# Hydrostatic Force

> <p class="bqhead">Hydrostatic Force</p>
> 
> $$F=P \times A$$
> $$P = \rho gh$$

In English:

$$\text{Force} = \text{Pressure}\times\text{Area}$$
$$\text{Pressure}=\text{Density}\times\text{Gravity}\times\text{Depth}$$

Density will always be given to you.  
Gravity is $9.8 \space \text m / \text s^2$ or $32.2 \space \text {ft} / \text s^2$.  
If your units for density is pounds, you don't have to include gravity in your calculations.

# Improper Integrals

<!-- > $$\texttt{IMPROPER INTEGRALS}$$ -->
> <p class="bqhead">Type I Improper Integrals</p>  
> 
> **TYPE 1:**
> **Infinity is one of the bounds**  
> Replace infinity with a limit.
> $$\int_A^\infty f(x)dx = \lim_{b\rarr\infty}\int_A^b f(x)dx$$
> Then solve for the definite integral.  
> The improper integral will converge if the term with $b$ goes to zero as $b\rarr\infty$.

<!-- > $$\texttt{IMPROPER INTEGRALS}$$ -->
> <p class="bqhead">Type II Improper Integrals</p>  
> 
> **TYPE 2: Vertical asymptote between bounds.**  
> Split into two integrals.
> $$\int_A^B f(x)dx \text{ where } |f(c)| = \infty$$
> $$=\lim_{b\rarr c} \int_A^b f(x)dx \space + \space \lim_{a\rarr c} \int_a^B f(x)dx$$
> Then solve for definite integral of each.  
> The original improper integral will converge if BOTH converge.

Also if both bounds are infinity, you also split the integral:

$$\int_{-\infty}^\infty f(x)dx = 
\lim_{a\rarr - \infty}\int_a^c f(x)dx \space + \space 
\lim_{b\rarr\infty}\int_c^b f(x)dx$$

## P-Test

HAHA! P-TEST! AS IN PEE! GET IT??

There are different p-tests for Type I vs. Type II integrals.


<!-- > $$\texttt{P-TEST}$$ -->
> <p class="bqhead">Type I P-Test</p>
> 
> $$\int_a^\infin \frac 1 {x^p}dx$$
> $$p > 1 \Rarr \text{CONV}$$
> $$p \le 1 \Rarr \text{DIV}$$

> <p class="bqhead">Type II P-Test</p>
> 
> $$\int_a^\infin \frac 1 {x^p}dx$$
> $$p \ge 1 \Rarr \text{DIV}$$
> $$p < 1 \Rarr \text{CONV}$$

Notice that in both cases, $p = 1 \Rarr \text{ DIV}$

<!-- # Limits

> $$\infty - \infty \ne 0$$ -->

# Series

$$\text{Sequence: } a_n$$  
$$\text{Partial sum: }S_N=\sum_{n=i}^N a_n$$
$$\text{Series: } S_\infty = \sum_{n=i}^\infty a_n$$

A **partial sum** is like the **"running total"** of a sequence, while a **series** is like the **"complete total"** of a sequence.

<div style="font-size: 3em; text-align: center;font-weight: bold;">BIG QUESTION: DOES THE SERIES CONVERGE OR DIVERGE?</div>

## Divergence Test

<!-- > $$\texttt{DIVERGENCE TEST}$$ -->
> <p class="bqhead">DIVERGENCE TEST</p>
> 
> $$\lim_{n\rarr\infty}a_n \ne 0 \Rarr S_\infty \text{ DIV}$$
> **"If a sequence doesn't converge to zero, its series will always diverge."**  

Divergence test tells you whether a series diverges, and nothing else.

Divergence test tells you nothing about whether a series WILL converge, only that it MIGHT or that it DEFINITELY WON'T.

**Always use divergence test first**. It's the easiest way to show that a series diverges, and there's no point in doing the other tests if it does.

## Gemoetric Series

<!-- > $$\texttt{GEOMETRIC SERIES TEST}$$ -->
> <p class="bqhead">GEOMETRIC SERIES TEST</p>
> 
> $$S_\infty = \sum_{n=i}^\infty a \cdot r^n$$
> $$|r| \ge 1 \Rarr S_\infty \text{ DIV}$$
> $$|r| < 1 \Rarr S_\infty = \frac{a_i}{1-r}$$
> ($a_i$ is the first term in the series)  
> 
> *You will get an exaxct value if the series converges.*

## Telescoping Series

<!-- > $$\texttt{TELESCOPING SERIES TEST}$$ -->
> <p class="bqhead">TELESCOPING SERIES TEST</p>
> 
> Simplify the partial sum, then take the limit of that to infinity.
> $$S_\infty = \lim_{N\rarr\infty}S_N$$
> *You will get an exact value if the series converges.*  
> 
> Look out for **partial fractions** and **logarithms**.

To see if something is a telescoping series, you have to just brute force **calculate a bunch of terms** and see if they cancel out :/  

Look out for partial fractions and logarithms tho: You may have to rewrite them before you can see their telescoping behavior.


## Finding the value of a series

The Geometric Series Test and the Telescoping Series Test are the only ones that give you an exact value if the series converges. (The other tests only tell you whether the series converges or diverges.)

> **If a question asks for you to compute the value of a (converging) series, you know it's either a GEOMETRIC or a TELESCOPING series.**

## Integral Test

<!-- > $$\text{INTEGRAL TEST}$$ -->
> <p class="bqhead">INTEGRAL TEST</p>
> 
> Rewrite the series as an integral, and find if that converges.
> $$a_n = f(n)$$
> $$\int_i^\infty f(x)dx \text{ DIV} \Rightarrow \sum_{n=i}^\infty a_n \text{ DIV}$$
> $$\int_i^\infty f(x)dx \text{ CONV} \Rightarrow \sum_{n=i}^\infty a_n \text{ CONV}$$
> <div style="text-align: center; font-weight: bold;">"A series matches the convergence/divergence behavior of its corresponding integral."</div>

<br>

Technically, there are some conditions, but I think they'll basically always be true for the functions we're looking at in this class:

$$f(x) > 0 \text{ on interval } i \le x < \infty$$
$$\lim_{x\rarr\infty}f'(x) < 0$$ 

In English: $f(x)$ must be above the $x$ axis within the bounds of the integral, and $f(x)$ must (eventually) always be decreasing.

### P-Test

From the integral test, we can derive the p-test for series: 

> <p class="bqhead">P-TEST (for series)</p>
>
> $$S_\infty = \sum_{n=i}^\infty \frac 1 {n^p}$$
> $$p > 1 \Rarr S_\infty \text{ CONV}$$
> $$p \le 1 \Rarr S_\infty \text{ DIV}$$

## Comparison Tests

You're asked if a sequence ($a_n$) converges/diverges. Pull another sequence out of your butt ($b_n$) to compare it with. 

> <p class="bqhead">DIRECT COMPARISON TEST</p>
>
> $$S_\infty = \sum_{n=i}^\infty a_n$$
> $$S_\infin < \text{CONV series} \Rarr S_\infin \text{ CONV}$$
> $$S_\infin > \text{DIV series} \Rarr S_\infin \text{ DIV}$$
<!-- > $$\text{compare with }\sum_{n=i}^\infty b_n $$
> $$a_n < b_n \text{ and } \sum_{n=i}^\infty b_n \text{ CONV} \Rarr S_\infty \text{ CONV}$$
> $$a_n > b_n \text{ and } \sum_{n=i}^\infty b_n \text{ DIV} \Rarr S_\infty \text{ DIV}$$ -->

Always do the direct comparison first. If it doesn't work out (e.g. your $b_n$ series is less than $a_n$'s but converges), then move on to the limit comparison test:

> <p class="bqhead">LIMIT COMPARISON TEST</p>
>
> $$\lim_{n\rarr\infty} \frac {a_n}{b_n} = L$$
> $$L = \infty \text{ or } 0 \Rarr \text{use different } b_n$$
> $$L \ne \infty \text{ nor } 0 \Rarr a_n \text{ \& } b_n \text{ have same behavior}$$

<!-- > $$\text{given }\sum_{n=i}^\infty a_n$$
> $$\text{compare with }\sum_{n=i}^\infty b_n$$ -->

## Approximating Values of Series

> <p class="bqhead">Series Approximations</p>
>
> $$S_\infty - S_N = R_N \le \int_N^\infty f(x)dx$$


Also, one of the TAs teaching this lecture wrote this up on the board, though I don't really get it:

$$S_N \le \sum_{n=i}^\infty a_n \le S_N + \int_N^\infty f(x)dx$$