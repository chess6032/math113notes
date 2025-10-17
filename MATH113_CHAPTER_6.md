<title>Math 113 Chapter 6</title>

> Math 113 (Calc 2)  
> Dr. Stephen Jones  
> Chapter 6  

# 6.1

(Separate file)

# 6.2

> 2025 01 13

## Preface

The first half of this class is to teach you take a context and model it using mathematics: to construct an expression to represent that idea. Specifically for this class, we'll model real-world stuff w/ integrals.

There are countless applications for integrals this class could use. But this class chooses to use a context that most people will already be familiar with: volumes. Does this mean that you will go on to find a bunch of volumes using integrals when for your job? Probably not. But by doing volumes, we all can follow along without having to learn some other science or something.

## Disc Method (Calculating Volumes via Integrals)

Disc method is one way to use integrals to find the volume of solids of rotation.

Let's consider the steps for Riemann summing discs to find the volume of a solid:

1. Break down the 3D solid into $\Delta x$ pieces. 
2. Find the VOLUME of each disc formed from the $\Delta x$ pieces.
3. Sum all the disc pieces together.

> Each "disc" is a cylinder on its side.  
> The cylinder's HEIGHT is $dx$,  
> while the cylinder's RADIUS is $f(x)$

$$ V_{disc} = \pi r^2 h$$
$$ h = dx $$
$$ V_{disc} = \pi r^2 dx $$
$$ r = f(x) $$
$$ V_{disc} = \pi (f(x))^2dx $$
> $$ V_{solid} = \int_a^b \pi \big (f(x) \big)^2 dx$$

# 6.5 - Mean Value Theorem

$$ \bar f = \frac{1}{b-a} \int_a^b f(x)dx$$
