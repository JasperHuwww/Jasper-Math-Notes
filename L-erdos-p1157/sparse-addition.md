# Four occupied positions on a sparse additive chart

[PROOF, provisional hand proof] The size of the ambient abelian group can be unrestricted. The only external counting input in §§1–2 is partite tetrahedron removal, in the same form as [three moves](three-moves.md).

## 1. Statement

Let $I,J,K$ be three sets in an abelian group, each of size at most $m$. Let
$$
     E\subseteq\{(u,v)\in I\times J : u+v\in K\},\qquad |E|\ge\delta m^2 .
$$
There are $\gg_\delta m^3$ triples $(u,v,g)$ with
$$
                   (u+\alpha g,v-\beta g)\in E
                       \quad(\alpha,\beta=0,1).                   \tag{1}
$$
In particular this is property (D) on the scale of the three name sets, for the partial Latin table with label $-u-v$ in $-K$. The equal labels occur at $00,11$. The estimate includes $g=0$, costing at most $m^2$. No restriction is imposed on the order of $g$. If the ambient group has odd order or no element of order two, distinct matched positions have distinct crossed labels.

## 2. Two popularity tests before removal

There are at least $\delta^2m^3$ ordered triples $(u,v,w)$ with $(u,v),(u,w)\in E$ by Cauchy. Put $\tau=\delta^2/4$. Discard triples for which $(v,w)$ has fewer than $\tau m$ common rows. This costs at most $\tau m^3$. For the rest the difference
$$
     d=w-v\in D=\{d : \#\{(a,b)\in K^2:a-b=d\}\ge\tau m\}
$$
since each common row gives a different pair. Thus $|D|\le m/\tau$.

Group these remaining triples by $(u,d)$. Discard groups of size less than $\tau^2m$, costing at most another $\tau m^3$. For any surviving group the value $u+d$ has at least $\tau^2m$ distinct representations as $(u+w)-v\in K-J$, one per triple of that group. Hence it belongs to a fixed set $P$ of size at most $m/\tau^2$.

Now use four parts indexed by $00,10,01,11$ with respective alphabets
$$
                           P,\quad -K,\quad -D,\quad J.
$$
Write $a_{\alpha\beta}$ for their entries. In the [additive square substitution](abelian-steps.md) put
$$
 u=-a_{10}-a_{11},\qquad v=a_{01}+a_{11},\qquad g=\sum a_{\alpha\beta}.
$$
Each test in (1) omits its own variable. Each surviving triple supplies the four entries
$$
                   (u+w-v,-u-w,v-w,w) .                          \tag{2}
$$
They pass with $g=0$. These tetrahedra are face-disjoint since any three entries determine the fourth by the zero sum and the four recover $(u,v,w)$. We have at least $\delta^2 m^3/2$ of them. Pad the alphabets to the same size $O_\delta(m)$, adding no faces on new vertices. By [partite hypergraph removal, Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) there are $\gg_\delta m^4$ tetrahedra. Each $(u,v,g)$ has at most $m$ representations since $a_{11}\in J$ determines the rest. This proves (1), with the constant decreased if needed at bounded $m$.

The second popularity test uses occurrences at a *fixed* row and difference. The first test ensures there are only $O_\delta(m^2)$ such groups. Neither a model of bounded index nor a bound for the full difference set of the input is needed.
