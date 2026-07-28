# HJB Shock Boundary

For initial value `V(0,x)=-|x|`, the Hopf-Lax viscosity
solution is `V(t,x)=-|x|-t/2`. The classical HJB
residual vanishes for `x!=0`, while the gradient is
undefined at `x=0`.

The gradient has Burgers states `u_L=1` and `u_R=-1`.
Rankine-Hugoniot speed: 0.0.
Lax entropy condition: True.
Distributional flux-jump coefficient: 0.0.

Thus classical differentiability fails, viscosity HJB
continues, and the differentiated conservation law holds
distributionally. This standard fixture is a presentation
boundary, not a new shock theorem.
