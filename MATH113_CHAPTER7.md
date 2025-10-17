# 7.7

## Trapezoidal Rule

The trapezoid method of approximating integrals uses trapezoids instead of rectangles. The top of the trapezoids are diagnoal lines connecting the point on its left side to the point on its right side.

Consider that the area of a trapezoid is equal to its width times the average of its sides' heights: $w \times \frac {(h_1 + h_2)}{2}$. Thus when we split a function into trapezoids, each would have an area of  $\frac 1 2 (y_L + y_R) \Delta x$.

$$ \sum = \frac{y_0 + y_1}2 \Delta x + \frac{y_1 + y_2}2 \Delta x + \frac{y_2 + y_3} 2 \Delta x + ... +\frac{y_{n-2} + y_{n-1}}2 \Delta x + \frac{y_{n-1} + y_n}2 \Delta x $$
$$ = \frac 1 2 \Delta x \Big ((y_0 + y_1) + (y_1 +  y_2) + (y_2 + y_3) + ... + (y_{n-2} + y_{n-1}) + (y_{n-1} + y_n)\Big) $$
$$ = \frac 1 2 \Delta x \Big(y_0 + y_1 + y_1 +  y_2 + y_2 + y_3 + ... + y_{n-2} + y_{n-1} + y_{n-1} + y_n \Big) $$
$$ = \frac 1 2 \Delta x \Big(y_0 + 2y_1 + 2y_2 + 2y_3 + ... + 2y_{n-2} + 2y_{n-1} + y_n \Big) $$
$$ = \Delta x \Big(\frac {y_0}2 + y_1 + y_2 + y_3 + ... + y_{n-2} + y_{n-1} + \frac{y_n}2 \Big) $$

> $$ \texttt{TRAPEZOID METHOD} $$
> $$ \sum = \Delta x \Big (\frac {y_0} 2 + y_1 + ... + y_{n-1} + \frac{y_n}2 \Big) $$
> <div style="text-align: center">Sum the y-values, remembering to halve the first & last, then multiply by Δx</div>

Notice that for the trapezoid method, **you will have one more y-value than you will have trapezoids**. (e.g. if you divide the function into four trapezoids, you would use *five* y-values when finding the approximate area.)

### Margin of Error

Trapezoid method is an approximation, and there's a handy formula for calculating the error of a trapezoidal approximation of an integral. 

> $$ | \text{error of } T_n| \le \frac{K(b-a)^3}{12n^2}$$

When we talk about error, you can think of that as ~~the distance between the trapezoids and the functions they're approximating.~~ 

Notice that the formula is $\le$. Therefore the value you compute when you solve $\frac{K(b-a)^3}{12n^2}$ will be the *maximum* error value. 

That formula will be given to you on the test. You don't need to memorize it. It will *not* tell you what those variables mean, which is thus: 

- $a, b = \text{integral's bounds}$
- $n = \text{number of trapezoids the function was divided into}$
- $K = \max|f''(x)| \text{ over the interval } [a, b]$
    - (you have to memorize this!!)
    - Because Dr. Jones is a true G, he will only give us functions that are strictly increasing or strictly decreasing&mdash;meaning that the max of $f''(x)$ will **always be $\boldsymbol{{f''(a)}}$ or $\boldsymbol{f''(b)}$**.
    - Note that it's the maximum *absolute value*, so **ignore negatives**. In other words, you're looking for the **maximum magnitude** of $f''(x)$ in the interval $[a,b]$.

> $$K = \max(|f''(a)|, |f''(b)|)$$
> <div style="text-align: center">(You have to memorize this!!!)</div>

## Simpson's Method

Simpson's Method seeks to find the integral of a function by representing it with parabolas. Defining a parabola/quadratic requires three points. So Simpson's Method takes the function, divides it into intervals where each interval has three points, then finds the area of the parabola defined in each interval. 

Consider that the area under a parabola is equal to $(y_L + 4y_M + y_R) \times \frac {\Delta x}{3}$

$$ \sum = (y_0 + 4y_1 + y_2)\frac {\Delta x}3 + (y_2 + 4y_3 + y_4)\frac {\Delta x}3 + (y_4 + 4y_5 + y_6)\frac {\Delta x}3 + ... + (y_{n-2} + 4y_{n-1} + y_n)\frac {\Delta x}3 $$
$$ = \frac {\Delta x}3 \Big ((y_0 + 4y_1 + y_2) + (y_2 + 4y_3 + y_4) + (y_4 + 4y_5 + y_6) + ... + (y_{n-2} + 4y_{n-1} + y_n)\Big) $$
$$ = \frac {\Delta x}3 \Big(y_0 + 4y_1 + y_2 + y_2 + 4y_3 + y_4 + y_4 + 4y_5 + y_6 + ... + y_{n-2} + 4y_{n-1} + y_n \Big) $$
$$ = \frac {\Delta x}3 \Big(y_0 + 4y_1 + 2y_2 + 4y_3 + 2y_4 + 4y_5 + 2y_6 + ... + 2y_{n-2} + 4y_{n-1} + y_n \Big) $$

> $$ \texttt{SIMPSON'S METHOD} $$
> $$ \sum = \frac{\Delta x }3 \Big( y_0 + 4y_1 + 2y_2 + ... + 2y_{n-2} + 4y_{n-1} + y_n \Big) $$
> <div style="text-align: center">Take the y-values. If you let the first be y<sub>0</sub>, then multiply all the odd ones by 4 and the even ones by 2 (but leave the first and last alone). Sum these values together, then multiply by (Δx/3).</div>