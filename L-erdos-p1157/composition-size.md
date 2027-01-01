# Large composition spaces force small Latin tables

[PROOF, provisional hand proof] This sharpens the dimension restriction in [composition directions](composition-directions.md). Suppose two direction spaces are nonzero and the common dimension $r$ is at least four. If the tensor has a basis of orthonormal inputs on one axis whose individual slices are isometries, then the order $m$ is at most eight. In particular this applies to any signed Latin tensor with the stated direction hypothesis.

## 1. The complementary representation

Use the unital coordinates of [§2](composition-directions.md), choosing the distinguished axis to be the left input. Write $E$ for the common direction space and $W=E^\perp$. Write $L_x y=xy$. The identities there show
$$
 L_x^\top=2\langle x,e\rangle I-L_x,\qquad
 xy+yx=2\langle x,e\rangle y+2\langle y,e\rangle x-2\langle x,y\rangle e .
$$
For the second identity first test the square of $x$ against arbitrary $z$, then polarize. For every $i\in E\cap e^\perp$ and $w\in W$ we have
$$
                      L_i L_w=-L_w L_i                              \tag{1}
$$
by (1) of the companion note and skewness. Left multiplication by $E$ preserves $E$ and $W$, by closure and the transpose identity.

For orthogonal imaginary units $i,j$ of $E$, their product $k=ij$ is a unit orthogonal to $e,i,j$. This follows by isometry and skewness. Apply (1) to $j$ and use $wi=-iw$ and its analogues. On $W$ we get
$$
                        L_i L_j=-L_{ij}.                            \tag{2}
$$
More generally the action reverses multiplication on $W$ for all of $E$. Indeed $L_jL_i=-L_iL_j$ for orthogonal imaginary units by composition, squares of imaginary units act by $-I$, and the unit acts by $I$. If $W\ne0$, this action is faithful since every unit vector of $E$ acts isometrically. Associativity of operator composition would force $E$ associative.

For $r=8$ this is impossible. In an associative $E$ an imaginary unit perpendicular to $e,i,j,k$ would commute with $k=ij$ by anticommuting with both factors, yet it anticommutes with $k$ and their product has norm one. Thus $W=0$.

## 2. Four directions

For $r=4$ and $W\ne0$, take $i,j,k$ as above. The operator $\Omega=L_iL_jL_k$ is $-I$ on $E$ by associativity and $+I$ on $W$ by (2). Every $L_w$ for $w\in W$ anticommutes with $\Omega$ by (1), so $WW\subset E$.

If $\dim W>4$, choose a vector $a$ of the stipulated input basis outside $E$ and write $a=p+w$ with $p\in E$, $w\in W$. Some unit $v\in W$ satisfies $wv=0$ by dimension. But then
$$
                 1=\|av\|=\|pv\|=\|p\|<1 .
$$
This proves the bound. The last argument only needs one isometric input outside $E$.

## 3. Large orders

For two compatible odd boards of order $m>8$ the two tested letter graphs consequently have **one or two** components each, with the same count. Three common boards force this on all three graphs. The order-sixteen factorization shows two is possible at two pivots. For any signed star factorization of order $m>8$ the squares of all two-mate products generate a group with at most two vertex orbits. This uses the two common boards of [composition directions §5](composition-directions.md), without any third board.

This argument cannot impose the common-sign condition on three independently chosen boards, and uses the exact isometries of a full table.
