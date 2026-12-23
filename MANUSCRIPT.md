# Beyond KKT: A Multiscale Geometry of Optimality, Sensitivity, and Information

**Open research manuscript · December 23, 2026 · AI-assisted derivation · Unreviewed**

## Abstract

We study the graph-indexed solution germ of an implicit optimality system and the jets of its smooth selections at nonsmooth interfaces. Two main results establish (i) a graph-size-independent multipoint Steiner decay estimate with a sufficient exponent independent of derivative order, without inverse row-summability, and (ii) a marked Steiner bound for differences between branch jets through a set of changed residual rows. A stronger weighted tensor norm under a row-summability assumption also yields analytic Taylor approximation bounds. Recursive elimination, spectral compression, stochastic response, dual quotients and information requirements complement the locality theory. These additional views include classical results and counterexamples rather than claims of six new mathematical theories. The arguments below are conditional and await independent review.

## 1. Setting

Let G=(V,E) be a finite connected undirected graph, with hop distance d. A graph family may have unbounded size. Let each node carry finite-dimensional primal-dual variables z_i and parameters p_i. Consider a residual F(z,p)=0 at a common base point (z̄,p̄). Residual spaces and variable spaces have matching block dimensions. Suppose F is C^m and K=D_z F is invertible there. The implicit function theorem defines a local smooth solution z(p). For an NLP this residual may come from stationarity, equality constraints, and binding inequalities on a regular active branch. This does not certify local minimality unless appropriate optimization assumptions hold.

For a nonempty terminal list I define τ(I) as the minimum number of edges in a connected subgraph containing I. Repeated nodes do not affect τ. In particular τ(i,j)=d(i,j). Let Z_m=D^m z(p̄). For a list J=(j_1,...,j_m), the block D^m_J z_i acts on directions supported at those parameter nodes.

We distinguish the **algebraic rooted trees** that index chain-rule contractions from the **graph Steiner trees** that measure spatial length. The two need not coincide. The idea is to connect the EDS literature [1,2] and inverse-map expansions [3], with a geometric analogy to tree decay in Gibbs fields [4].

## 2. Implicit differentiation and rooted trees

Put w(p)=(z(p),p), W_1=(Z_1,I), W_k=(Z_k,0) for k≥2. Write Π_m for all unordered set partitions of {1,...,m} into nonempty blocks; h_B is the ordered list of directions with labels in B.

$$
Z_1=-K^{-1}F_p,\qquad
Z_m[h_1,\ldots,h_m]=-K^{-1}
\sum_{\pi\in\Pi_m,\ |\pi|\ge2}
D^{|\pi|}F[W_{|B|}[h_B]:B\in\pi].
$$

**Proof.** The multivariate chain rule expands D^m(F∘w) as a sum over partitions. Differentiating a summand either adds a singleton block or inserts the new label into one existing block; induction accounts for every partition exactly once. For m≥2, the one-block term is K Z_m, because higher derivatives of the parameter identity vanish. Move it to the other side. Iteration terminates because each child of a partition with two or more blocks has smaller order. Each internal branching vertex represents a residual derivative; each implicit factor has an inverse K edge. This gives a rooted-tree contraction formula with at most m−1 branching vertices.

## 3. Uniform multipoint Steiner decay without a volume-growth assumption

### Assumption A (finite range and uniform regularity)

Use Euclidean block norms and their direct-sum norm. Fix R≥1 and q such that every radius-R ball has at most q nodes, uniformly in the family. Each residual block F_i depends only on (z_v,p_v) with d(i,v)≤R. At the base point assume

$$
\|K\|_2\le L,\qquad \|K^{-1}\|_2\le\kappa.
$$

Every block of F_p has norm at most L_p. Each multilinear block of D^kF has norm at most L_k for 2≤k≤m. These constants do not depend on graph size.

### Lemma 3.1 (exponential conjugation)

Let f:V→R be 1-Lipschitz. Let W_f multiply block i by exp(b f(i)). If

$$
0<b\le \frac{1}{R}\log\left(1+\frac{1}{2\kappa q L}\right),
$$

then

$$
\|W_f K^{-1} W_f^{-1}\|_2\le 2\kappa.
$$

**Proof.** E=W_f K W_f^{-1}−K has block E_ij=(exp(b(f(i)−f(j)))−1)K_ij. It vanishes when d(i,j)>R. Otherwise its norm is at most (exp(bR)−1)L. The matrix of block norms has row and column sums at most qL(exp(bR)−1). The Schur inequality bounds its Euclidean operator norm by that number and therefore also bounds ||E||_2. The chosen exponent makes ||K^{-1}E||_2≤1/2. The Neumann series gives ||(K+E)^{-1}||_2≤2κ. Similarity gives the conclusion. No bound on distant sphere sizes is needed.

### Lemma 3.2 (gluing terminal weights)

Define f_J(i)=τ(i,J). Connecting i to i' by a shortest path proves |f_J(i)−f_J(i')|≤d(i,i'). Write ||u||_J=||W_{f_J}u||_2.

Let A be a k-linear residual derivative with block norm at most L_A, supported on tuples (i,v_1,...,v_k) with d(i,v_r)≤R for every r. Then

$$
\|A[u_1,\ldots,u_k]\|_{J_1\cup\cdots\cup J_k}
\le L_A q^k e^{bkR}\prod_r\|u_r\|_{J_r}.
$$

**Proof.** The union of the input trees connecting (v_r,J_r) and paths i→v_r connects (i,J_1,...,J_k). Its length is at most kR+Σ_r τ(v_r,J_r). Hence the exponential output weight is bounded by exp(bkR) times the product of input weights. Bound the weighted norm at output i by L_A exp(bkR) times the product over r of the sums of weighted block norms of u_r on B(i,R). The ball-sum operator has row and column sums at most q and thus Euclidean norm at most q. For scalar vectors a_r, ||∏_r a_r||_2≤∏_r||a_r||_2 by bounding all but one factor in maximum norm. Combining the estimates proves the lemma.

### Theorem 3.3 (uniform multipoint Steiner bound)

Under Assumption A choose the exponent b from Lemma 3.1. Put g=2κ, P_1=√q exp(bR)L_p and N_k=q^k exp(bkR)L_k. Define the graph-independent constants

$$
A_1=g P_1,\quad U_1=1+A_1,\qquad
A_m=g\sum_{\pi\in\Pi_m,\ |\pi|\ge2}
N_{|\pi|}\prod_{B\in\pi}U_{|B|},\quad U_m=A_m\ (m\ge2).
$$

For local unit directions h_r supported at j_r, let J=(j_1,...,j_m). Then

$$
\|D^m z(\bar p)[h_1,\ldots,h_m]\|_J\le A_m,
\qquad
\boxed{\|D^m_J z_i\|\le A_m e^{-b\tau(i,J)}}.
$$

**Proof.** The weighted F_p h_1 is supported within radius R of j_1 and has norm at most P_1. Lemma 3.1 gives the first-order bound. The lifted W_1 has norm at most 1+A_1; higher lifted derivatives have zero parameter component. In the partition recursion of Section 2, apply Lemma 3.2 to each derivative contraction and Lemma 3.1 with f_J to its inverse. Each child has lower order, so induction yields the displayed recursion. One block of the weighted vector is bounded by its total norm. Taking the supremum over local unit directions gives the block estimate.

The same b works for all finite derivative orders for which the assumptions hold. A_m may grow with order. The theorem covers bounded-degree regular trees; it does not assert summability over all choices of terminals. Its exponent is a sufficient certificate, not an optimal decay rate.

## 4. Nonsmooth optimality maps: marked Steiner locality between branches

For an inequality g(x,p)≤0, keep its multiplier λ in a fixed-dimensional primal-dual representation. A binding branch uses the residual row g=0, whereas a nonbinding branch uses λ=0. Stationarity remains present on both. Assign residual rows to graph nodes. The nonsingularity of every relevant branch is an assumption, not a consequence of this representation.

Let two smooth residuals F^+,F^- satisfy Assumption A at the same (z̄,p̄), with uniform constants and the same block spaces. Suppose their block functions agree outside a nonempty set S of residual nodes in a neighborhood of the base point. Both vanish at (z̄,p̄). Write z^± for their local implicit extensions. They need not be feasible outside their validity domains.

Define f_{J;S}(i)=min_{s∈S}τ(i,J,s) and ||u||_{J;S}=||W_{f_{J;S}}u||_2. This weight is 1-Lipschitz because it is a minimum of 1-Lipschitz functions.

### Lemma 4.1 (marked product)

The bound in Lemma 3.2 holds with output weight f_{J;S} if exactly one input weight is marked by S. It also holds with all input weights unmarked when A vanishes outside residual rows S.

**Proof.** In the first case choose a connecting tree for the marked input containing a minimizing node s∈S. The union used in Lemma 3.2 contains that node. In the second case the output node itself belongs to S wherever the block is nonzero. The same length inequality and Schur estimate apply.

### Theorem 4.2 (marked Steiner bound for branch jets)

For every fixed order m and terminal directions as above, there are constants B_m independent of graph size and |S| such that

$$
\|(D^m z^+-D^m z^-)[h_1,\ldots,h_m]\|_{J;S}\le B_m,
$$

and

$$
\boxed{\|D^m_J z_i^+-D^m_J z_i^-\|
\le B_m e^{-b\min_{s\in S}\tau(i,J,s)}}.
$$

The exponent b is the same as in Theorem 3.3.

**Proof.** Set Δ=plus minus minus, and N_1^Δ=2L q exp(bR). At order one,

$$
K^+\Delta Z_1=-\Delta F_p-\Delta K Z_1^-.
$$

The two differences of residual factors are supported in S. For a terminal direction at j_1, ΔF_p h_1 has support S∩B(j_1,R), so its marked norm is at most 2P_1. Lemma 4.1 bounds the second term by N_1^Δ A_1. Lemma 3.1 gives B_1=g(2P_1+N_1^Δ A_1).

For m≥2 write K^± Z_m^±=−T_m^±, with T_m the partition sum. Subtraction gives

$$
K^+\Delta Z_m=-\Delta K Z_m^--\Delta T_m.
$$

The first term has marked norm at most N_1^Δ A_m. For each partition with k≥2 blocks, subtract contractions by replacing the residual derivative first and then one child at a time (a multilinear telescoping identity). The residual derivative difference has block norm at most 2L_k and is supported in S. All remaining terms contain a single difference of a child jet, whose parameter component is zero. Lemma 4.1 and induction imply that one may choose

$$
B_m=g\left[N_1^\Delta A_m+
\sum_{\pi,\ |\pi|\ge2}N_{|\pi|}
\left(2\prod_{B\in\pi}U_{|B|}
+\sum_{B\in\pi}B_{|B|}\prod_{C\in\pi,C\ne B}U_{|C|}\right)\right].
$$

The recursion involves only lower-order B's. Apply Lemma 3.1 with marked weight, take one block and then its multilinear norm. This completes the proof.

In the additive parameter case the first-order identity is simply

$$
(K^+)^{-1}-(K^-)^{-1}
=-(K^+)^{-1}(K^+-K^-)(K^-)^{-1}.
$$

At higher order the marked tree generalizes the requirement that a change in response passes through changed residual rows.

### Corollary 4.3 (finite perturbations across actual branches)

Suppose an actual locally Lipschitz solution selection z(p) on a convex neighborhood takes values in finitely many C^1 branches with uniform first-order constants from Theorem 3.3 at every relevant point. For a segment p+th contained in that neighborhood,

$$
\|z_i(p+h)-z_i(p)\|\le A_1\sum_j e^{-bd(i,j)}\|h_j\|.
$$

**Proof.** The restriction to the segment is absolutely continuous. At almost every t it is differentiable. A sequence of difference quotients has a subsequence using a single branch, by finiteness. Continuity implies the branch agrees at t; hence the derivative along the segment equals that branch derivative applied to h. The first-order bound and the triangle inequality bound its norm. Integrate over t. At full differentiability points the same reasoning for each input direction bounds each Jacobian block. Limits and convex combinations preserve these block bounds, so every Clarke generalized Jacobian obeys them.

**Limitations.** Branch jets are not higher classical derivatives of the nonsmooth solution map. Distant switches may produce arbitrarily small but exact kinks. The theorem does not cover discontinuous selection, jumps between distinct solutions, singular branches, nonunique multipliers without a common representation, or an efficient procedure for enumerating contact modes. For example, the solution to min (x−p)^2/2 subject to x≥0 is max(0,p), which is not differentiable at zero.

## 5. Stronger weighted row-sum theory and analytic local approximation

For a block multilinear map T with one output and s input nodes define

$$
|T|_{b,s}=\max_i\sum_{j_1,\ldots,j_s}
e^{b\tau(i,j_1,\ldots,j_s)}\|T_{i;j_1,\ldots,j_s}\|.
$$

Assume |K^{-1}|_{b,1}≤g_∞, |F_p|_{b,1}≤M_p, and |D^kF|_{b,k}≤M_k, uniformly in graph size.

**Composition lemma.** For compatible graph-indexed multilinear operators A,B_r, with arities k,s_r,

$$
|A(B_1,\ldots,B_k)|_{b,\sum_r s_r}
\le |A|_{b,k}\prod_r|B_r|_{b,s_r}.
$$

The union of a tree connecting i,v_1,...,v_k and trees connecting each v_r,J_r is connected. Thus τ(i,J_1,...,J_k)≤τ(i,v_1,...,v_k)+Σ_rτ(v_r,J_r). Expand the composition block over intermediate nodes, use this inequality for the exponential weights, sum first over each input list J_r and finally over v_r. This proves the lemma, including arbitrary permutations of inputs.

**Theorem 5.1.** Put a_1=g_∞M_p, c_1=1+a_1, and a_m=g_∞Σ_{π:|π|≥2} M_|π|∏_{B∈π}c_|B|, c_m=a_m for m≥2. Then |Z_m|_{b,m}≤a_m. Proof: apply the composition lemma in the partition recursion and induct. Unlike Theorem 3.3 this controls simultaneous perturbations in block maximum norm.

If Q_{i,r} deletes all parameter blocks outside B(i,r), the difference between Z_m evaluated on full and restricted arguments has norm at block i at most a_m exp(−br)∏||h_l||_∞. Indeed, each deleted term has a terminal farther than r and thus Steiner length exceeding r.

The weighted inverse assumption follows from pointwise EDS C exp(−ad(i,j)) when sup_i Σ_j exp(−(a−b)d(i,j)) is finite. Bounded degree alone is not sufficient. This explains the distinction between Sections 3 and 5.

**Analytic majorant.** Suppose M_k/k!≤M R_0^(−k) for k≥2 and F is analytic locally with the corresponding uniform Taylor derivative bounds. Let A(t)=Σ_{m≥1} a_m t^m/m!. The scalar majorant satisfies

$$
A(t)=a_1t+g_\infty\sum_{k\ge2}\frac{M_k}{k!}(t+A(t))^k.
$$

The analytic implicit function theorem applies to this scalar equation at (t,A)=(0,0): the derivative of the left-hand residual with respect to A is one. The Taylor coefficients are nonnegative by the partition recursion. On some graph-independent t_0>0 the series converges and A(t_0)=s_0<∞, hence a_m≤m!s_0 t_0^(−m). The vector Taylor series converges absolutely in block maximum norm for ||h||_∞<t_0. To identify it with the implicit branch, choose t_0 small enough that the series and parameter increment stay inside the uniform analytic residual neighborhood; substitution of the convergent series yields zero residual, and local implicit uniqueness identifies the germ. Along this analytic continuation the series defines the chosen solution, not an arbitrary global optimizer.

Let θ=||h||_∞/t_0<1. Approximate z_i(p̄+h) by order-Q Taylor terms evaluated on Q_{i,r}h. Summing the deleted high-order terms and the spatial truncation errors gives

$$
\|z_i-\widehat z_i\|
\le \frac{s_0}{1-\theta}
\left[\theta^{Q+1}+e^{-br}\theta(1-\theta^Q)\right].
$$

This does not say that the Taylor coefficients themselves can be computed without global information.

## 6. Recursive KKT and finite-range inverse models

Partition the residual F=(F_a,F_b). If ∂_b F_b is invertible, locally solve F_b=0 as z_b=φ(z_a,p), and define F_eff=F_a(z_a,φ(z_a,p),p). Zeros correspond exactly to zeros of the full residual within the local chart. Differentiating φ gives the reduced Jacobian K_aa−K_ab K_bb^(−1)K_ba. Eliminating several blocks in different orders gives the same local reduced zero set when all eliminations exist and the same retained variables are used. This is the nonlinear implicit version of Schur reduction. It does not imply that reduced residuals remain sparse.

A constructive approximation is possible for any invertible real K with singular values in [σ,L], σ>0. Define

$$
P_k=L^{-2}\sum_{\ell=0}^k(I-L^{-2}K^\top K)^\ell K^\top.
$$

Then ||K^(-1)−P_k||_2≤σ^(-1)(1−σ²/L²)^(k+1), from the finite geometric series and the singular values. If K has graph range R, P_k has range at most (2k+1)R. Replacing inverse factors by such a finite-range approximation in a fixed-order tree recursion is stable under uniform weighted inverse approximation: telescope every inverse occurrence and every child contraction, applying the composition lemma. At fixed order the error is bounded by a polynomial in the residual and inverse bounds times the weighted inverse error. A Euclidean polynomial approximation alone does not certify the weighted row norm.

Open research target: an approximate renormalization operation with uniform error and complexity estimates over scales. Exact elimination does not establish a nontrivial renormalization fixed point.

## 7. Spectral KKT: response modes

For an observable u=Ez and parameter directions Cξ, the first-order response matrix is B=−EK^(-1)F_p C. Its singular values s_j measure goal-dependent response rather than the eigenvalues of indefinite K.

By Eckart–Young [6], among rank-k linear approximations the minimum operator error equals s_(k+1), while for standard Gaussian ξ the minimum squared mean error equals Σ_{j>k}s_j². The operator lower bound follows because the kernel of any rank-k approximant intersects the span of the first k+1 right singular vectors. The truncated SVD attains both bounds.

If the scaled observable has Hessian norm at most H_2 along the segment, the nonlinear response error after deleting modes is at most s_(k+1)||ξ||_2+H_2||ξ||_2²/2.

**Counterexample:** F(z,p)=z−p, E=C=I. Spatial locality is exact, but all singular values equal one. No rank-k approximation for k<n has operator error below one. EDS alone does not imply low tensor rank or spectral decay.

## 8. Stochastic KKT: uncertainty through the solution map

Let h=ε Cξ for standard Gaussian ξ and u a smooth observable. Assume a global third-derivative bound H_3 in scaled coordinates (or use a separately controlled tail argument). Taylor's theorem gives

$$
\mathbb E[u(\bar p+h)] = u(\bar p)+
\frac{\epsilon^2}{2}\sum_j D^2u[Ce_j,Ce_j]+r,\qquad
\|r\|\le\frac{H_3\epsilon^3}{6}\mathbb E\|\xi\|_2^3.
$$

The first-order covariance is ε²BBᵀ. With globally bounded second derivative the L² first-order remainder is at most ε²H_2(E||ξ||⁴)^(1/2)/2. Cauchy–Schwarz bounds the covariance correction at fixed dimension by O(ε³). Local analyticity alone cannot justify dropping unbounded Gaussian tails.

For square-integrable u, expand in orthonormal multivariate Hermite polynomials, u=Σ_α v_α H_α. Parseval gives the squared error of retaining an index set as Σ of omitted ||v_α||². This is a statistical projection, not a distinction between noise and signal. Whitening correlated noise can destroy graph locality.

For any observation Y, the optimal L² predictor is E[u|Y]. Expand the square and condition the cross term on Y to obtain the exact Pythagorean identity. This is an optimal predictor, not a proof of optimal partially observed control.

## 9. Quotient KKT: invariant dual action

For a strictly convex QP with fixed H≻0 and A, stationarity is Hx+q+Aᵀλ=0. Define η=Aᵀλ. Positive diagonal rescaling of inequalities rescales λ inversely and preserves η. The ambient quotient R^m/ker Aᵀ is isomorphic to range Aᵀ.

For observable u=Ex put M=EH^(-1)Aᵀ. A linear encoder L admits a linear decoder T with TL=M if and only if ker L⊆ker M. Necessity follows by applying TL to the kernel; sufficiency follows by defining T(Lλ)=Mλ on range L and extending linearly. The least exact linear encoder dimension is rank M. Approximate dual action yields observable error −M(λ̂−λ*).

This is a linear ambient-space statement, not a quotient theorem for a feasible multiplier cone. It does not ensure complementarity or feasibility. For min (x−2)^2/2 subject to x≤1 and 2x≤2, multipliers (1,0) and (0,1/2) give the same action and optimum x=1; zero multipliers reconstruct x=2, which violates both inequalities. Representation-invariant constrained stationarity already has a natural formulation using normal cones [8].

## 10. Information KKT: a one-step benchmark

Let Y=Bξ for standard Gaussian ξ, with positive covariance eigenvalues v_j=s_j². For squared distortion D, the classical Gaussian rate-distortion function [7] is

$$
R(D)=\frac12\sum_j\max(0,\log_2(v_j/\theta)),\qquad
\sum_j\min(v_j,\theta)=D
$$

for 0<D<Σv_j, and R(D)=0 above that range. In the covariance eigenbasis the Gaussian entropy bound gives I(Y;Ŷ)≥(1/2)Σ_j max(0,log₂(v_j/d_j)), where d_j is coordinate mean squared distortion. Minimize over Σd_j≤D to get reverse water filling; independent backward Gaussian channels achieve it. Data processing implies that any finite-message encoder with at most 2^b messages needs b≥R(D).

This is a one-step mutual-information benchmark, not an algorithmic complexity bound or a causal closed-loop communication rate. If the unobserved part of a centered linear response is independent of observed information, its covariance trace is the minimum possible squared prediction error. Tree-EDS instead supplies sufficient local radii. Matching necessary radii need nondegeneracy assumptions; the identity counterexample has no distant information requirement.

## 11. Branch atlas for convex QPs

For a strictly convex QP with affine parameter-dependent linear objective and constraints, each independent candidate binding set I produces an affine solution of the equality-constrained KKT system. Its validity region is the polyhedron defined by primal feasibility and nonnegative binding multipliers. Every valid branch solves the convex QP; on overlaps the primal solution agrees by strict convexity. Conversely, a feasible optimum admits a nonnegative representation of its normal in an independent subset of active normals by elimination of conic dependencies. This yields a valid branch. Degenerate multipliers need not agree across branch representations. The marked locality theorem requires a common base in fixed coordinates and is not automatically applicable to every atlas.

## 12. Reproducible checks and open questions

The accompanying scripts use synthetic systems. See [RESULTS.md](RESULTS.md) for numerical tables and the analytic binary-tree example separating uniform Euclidean conditioning from row summability. The nonlinear chain uses objective xᵀHx/2+γΣ_i(exp(x_i)−1−x_i)−pᵀx, with H=I+cL_path. At p=0, G=(H+γI)^(-1). For repeated terminal direction e_j, the first three jets are v_1=Ge_j, v_2=−γG(v_1²), v_3=−γG(v_1³+3v_1v_2), with componentwise products. The partition recursion evaluates orders through six. For a single constraint x_s≥0, the binding branch replaces G with G_B=G−G_:s G_s:/G_ss. At a common zero-multiplier interface the local jet jumps decay away from s. This example does not validate general robot contact.

A complete binary tree with K=μI−A_tree, μ=2.85>2√2, provides a uniformly conditioned finite-range example. Its inverse row sum grows with depth, while the fixed-terminal Euclidean bound remains applicable. This illustrates why pointwise and row-sum locality must be distinguished.

Outstanding questions: optimal decay exponents; sharp growth of A_m; uniform tensor-rank estimates under extra hypotheses; controlled multiscale elimination; singular and discontinuous branch interfaces; joint locality and information lower bounds; actual closed-loop feasibility and stability; independent novelty and proof checks. No global generalized higher-order derivative theorem or universal KKT upgrade has been established.

## References

[1] S. Shin, M. Anitescu, V. M. Zavala, Exponential decay of sensitivity in graph-structured nonlinear programs, SIAM Journal on Optimization 32 (2022), 1156–1183. https://doi.org/10.1137/21M1391079

[2] S. Na, M. Anitescu, Exponential decay in the sensitivity analysis of nonlinear dynamic programming, SIAM Journal on Optimization 30 (2020), 1527–1554. https://doi.org/10.1137/19M1265065

[3] S. G. G. Johnston, J. Prochno, Faà di Bruno's formula and inversion of power series, Advances in Mathematics 395 (2022), 108080. https://doi.org/10.1016/j.aim.2021.108080

[4] L. Bertini, E. N. M. Cirillo, E. Olivieri, A combinatorial proof of tree decay of semi-invariants, Journal of Statistical Physics 115 (2004), 395–413.

[5] S. M. Robinson, Strongly regular generalized equations, Mathematics of Operations Research 5 (1980), 43–62. https://doi.org/10.1287/moor.5.1.43

[6] C. Eckart, G. Young, The approximation of one matrix by another of lower rank, Psychometrika 1 (1936), 211–218.

[7] T. M. Cover, J. A. Thomas, Elements of Information Theory, 2nd ed., Wiley, 2006.

[8] R. T. Rockafellar, R. J.-B. Wets, Variational Analysis, Springer, 1998.
