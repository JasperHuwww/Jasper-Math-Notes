# Finite inputs for the two-colour argument

## Historical proof through seventeen blocks

The new all-size argument in [flags.tex](flags.tex), [forest.tex](forest.tex) and [clusters.tex](clusters.tex) supersedes every computation in this file. To test it directly use python3 -I -B check_forest.py. Optional sampling with --census uses the earlier layer and completion files described here. The section and lemma numbers below refer to the archived seventeen-block version.

The finite input in Section 8 of the archived draft is Lemma 8.7. The search-free [Section 7.3](analytic.tex) reaches thirteen blocks. The proof for fourteen through seventeen uses the same component search, without the older transfer computation below. Use a fresh copy without a tmp directory. The programs need Python 3 with its standard library and C++17 with GCC or Clang bit operations. Keep assertions enabled.

~~~sh
mkdir -p tmp
clang++ -O2 -Wall -Wextra -pedantic -std=c++17 starcheck.cpp -o tmp/starcheck
clang++ -O2 -Wall -Wextra -pedantic -std=c++17 witness.cpp -o tmp/witness
python3 -I -B cores.py 10
python3 -I -B clustercheck.py
python3 -I -B covercheck.py 9 16 > tmp/table.txt
cmp tmp/table.txt support-table.txt
~~~

1. [cores.py](cores.py) and [check_triples.py](check_triples.py) use one representative per internal family. Every merge uses a relabelling. They generate 1, 1, 2, 4, 19, 115, 1095, 13695 and 209420 families in sizes 2 through 10. Caches in tmp/cores_v1 are written by atomic rename per layer, and also per batch for size 10.
2. [starcheck.cpp](starcheck.cpp) orders the internal points by decreasing degree and enumerates possible new neighbours at each vertex. Previous choices determine the neighbours with smaller labels. The cost is final degree minus two minus the number of incident fans. It cannot be negative, and total cost cannot exceed $m-p-6$ for a component of nonnegative excess. The degree-one test prunes if too few unused endpoints remain even before crediting new neighbours. The final traversal in [fancheck.cpp](fancheck.cpp) explores all angle components meeting an internal angle.
3. [witness.cpp](witness.cpp) reconstructs the relevant component from its printed blocks. It checks linearity, private and internal points, the angle count, the excess and the uniqueness bound. It counts unordered witness angles, then the union of their endpoint blocks. [covercheck.py](covercheck.py) streams records in batches, retaining only summaries in tmp/supports_v1 by atomic rename. Restart with the same commands and unchanged sources to resume. After any change use a fresh copy. No random choices enter this computation.
4. [support-table.txt](support-table.txt) has one row per nonempty class indexed by block count $m$, internal block count $p$ and a 0/1 flag for strictly positive excess. It gives the number of records, maximum excess, minimum number of witness angles and minimum number of distinct blocks in witnesses. Column minima need not occur in the same record. There are 14,171,570 records, including 12,480,051 at size 16. These are counts of choices on labelled representatives, without dividing by automorphisms. At positive excess each row has minimum block count at least five or $p$ plus that minimum at least eleven.
5. [clustercheck.py](clustercheck.py) tests the residual case with five internal blocks in sixteen. It enumerates 312 choices and 271 selections with maximum score $-2$. It uses a separate Python implementation of components and witnesses.
6. A second clean run with -O2 reproduced the -O3 table and every layer exactly. In an early development run an escaped newline was written literally in the size-ten batches. The resulting 55 lines were rejected before the proof search. Corrected batches and the independent empty-directory rebuild agree on 209,420 lines.

Optional cross-checks use the same tmp directory after the main run.

~~~sh
clang++ -O2 -Wall -Wextra -pedantic -std=c++17 fancheck.cpp -o tmp/fancheck
python3 -I -B spotcheck.py
python3 -I -B stars.py 15
python3 -I -B clustercheck.py 15 1000
~~~

[spotcheck.py](spotcheck.py) compares the star pruning to all 213,247,044 completions on eighteen individual cores at size sixteen. The full multisets of 72,524 retained records matched after relabelling. It also checked 94 records directly in Python and tested examples of components glued along a triangle. [stars.py](stars.py) saves raw size-fifteen records. Sampling every thousandth row within batches gave 1,504 records and 10,887 witness requests. The exploratory [supports.py](supports.py) does not enter the proof. [ClusterBounds.lean](ClusterBounds.lean) checks arithmetic consequences only. No Lean certificate for the census is supplied.

## Historical computation through fifteen blocks

This section documents an earlier proof, superseded by Section 8. Its section numbers refer to the earlier draft. It is not needed to reproduce Lemma 8.7. The following commands reproduce the computer-assisted part from a clean source directory. Use a fresh directory without cached results for a new check, especially after modifying any program. Python needs only its standard library. The C++ programs use C++17 with GCC or Clang builtins for bit operations. Keep assertions enabled.

~~~sh
mkdir -p tmp
clang++ -O2 -std=c++17 -Wall -Wextra -pedantic fancheck.cpp -o tmp/fancheck
clang++ -O2 -std=c++17 -Wall -Wextra -pedantic donors.cpp -o tmp/donors
python3 -I -B cores.py 8
for m in 9 10 11 12 13 14
do
    python3 -I -B scan.py "$m" || exit 1
done
cat tmp/fans_v1/*.txt | tmp/donors > tmp/results.txt
cmp tmp/results.txt fan-table.txt
python3 -I -B orbit_check.py
~~~

[Detailed expected output](fan-table.txt) is grouped by $m,p,E$. The number of records counts all choices of private completions for one representative of each internal family, before any reduction by its automorphisms. The margin tests all tight subfamilies after deleting up to five triples, for $m\le12$. Eligible counts apply only to $p=8$. Here 999 means no test was needed for that column. The extension minima apply to $E>0$. The program counts the initial family itself and every permitted ordered sequence of new blocks up to the size limit. Each term in a total of $1000w$ is rounded down before summation. The sentinel 999999 corresponds to zero extensions tested. No floating point arithmetic is involved.

- [cores.py](cores.py) and the canonical relabelling routine in [check_triples.py](check_triples.py) generate the internal families. The number of new points per inserted block is one. The two initial triples meet, and every uncovered pair is permitted subsequently, even with no common neighbour.
- [fancheck.cpp](fancheck.cpp) selects all private pairs, with a different new leaf for each. It tests internal degrees, fan and angle counts, then explores all components meeting an internal angle. [scan.py](scan.py) batches deterministic ranges of core indices. Each result and its metadata are moved into place atomically. A rerun with the same code resumes complete batches. No random seed is needed.
- [donors.cpp](donors.cpp) rediscovers the component from the printed triples, checks its uniqueness by $A+x<6(m-1)$ and counts possible extra angles. It checks tight intersections and eligibility, then tries every allowed extension in the proof. Neither equality of distinct unlabelled representations nor exact counts of isomorphism types are assumptions.
- [orbit_check.py](orbit_check.py) compares the new calculation against a separate search with a labelled initial loose triangle. If $G$ is an internal family, its automorphism group acts on the choices of private pairs. For each completed family the stabilizer is its full automorphism group, since private points are determined by these pairs. A labelled initial loose triangle has $6L$ choices. Fixing it pointwise forces every remaining block and point by successive loose triangle steps. Hence each completion record contributes $6L/|\operatorname{Aut}(G)|$ to the rooted census, after summing over the orbit. Through $m=13$ both counts agree. At $m=14$ the orbit calculation predicts $18,446,766$ ties and $3,318,561$ strictly positive records. A separate rooted count at that size has not been used. The checker also independently verifies 2,117 sampled records, including the projected forest identity.
- [charges.py](charges.py) is an earlier independent Python check for the case of at most thirteen blocks in the enlarged family. [beam.py](beam.py) is a deterministic heuristic experiment on the whole-family deficit. It is not part of the proof.

Two clean builds at -O3 and -O2 agreed byte for byte on the table. The separate assertion of uniqueness was then added and the result checked again. The search did not use Lean or any remote verifier.

## Independent search from a labelled triangle

[Rooted search](rooted.cpp) takes a limit on the number of blocks, not on the number of vertices. For example, from this project directory one can use the following commands when tmp/reproduce does not yet exist.

~~~sh
mkdir -p tmp/reproduce/tmp
clang++ -O2 -Wall -Wextra -pedantic -std=c++17 rooted.cpp -o tmp/reproduce/rooted
cd tmp/reproduce
./rooted 13
~~~

The calculation is deterministic. A local binary checkpoint stores the next index in the fixed list of depth-five subtrees and the accumulated rows. A temporary file is atomically renamed after every completed subtree. Reuse it only with the same search version, architecture and compiler ABI. Do not copy checkpoints between machines. Use a new empty run directory after a code change. Rows are indexed by m, the number of blocks. J is the sum of j over component angles, equal to 3L. The reported ratio J/A is unreduced. The columns headed ties and above count records with E=0 and E>0. The next three entries give maximum p and minimum and maximum x among records with E≥0, with sentinels -1,999,-1 if there are none. Each witness lists the triples of one maximizing record with distinct letters denoting distinct vertices. Labelled search records and isomorphism types are different quantities.

~~~text
m count max_J/A max_J-2A ties above core_max extra_min extra_max witness
3 1 3/3 -3 0 0 -1 999 -1 abc ade bdf
4 6 9/6 -3 0 0 -1 999 -1 abc ade bdf afg
5 36 15/9 -3 0 0 -1 999 -1 abc ade bdf afg beh
6 230 24/13 -2 0 0 -1 999 -1 abc ade bdf afg beh efi
7 1551 30/16 -2 0 0 -1 999 -1 abc ade bdf afg beh ahi dhj
8 10905 39/20 -1 0 0 -1 999 -1 abc ade bdf afg beh ahi dhj efk
9 79181 48/24 0 16 0 3 3 3 abc ade bdf afg beh ahi dhj efk fhl
10 589629 54/27 0 666 0 4 3 5 abc ade bdf afg beh ahi bgj dgk dhl efm
11 4480239 63/31 1 12540 315 5 3 8 abc ade bdf afg beh ahi bgj dgk dhl efm egn
12 34606794 72/35 2 165572 11424 6 3 11 abc ade bdf afg beh ahi bgj dgk dhl efm egn fho
13 270976554 81/39 3 1832016 225246 7 4 14 abc ade bdf afg beh ahi cdj cek cfl chm dhn efo fhp
~~~

The unlabelled audit [check_triples.py](check_triples.py) instead grows **all** uncovered pairs with a common neighbour. It canonicalizes the resulting triple systems by colour refinement and individualization. Only components involving every block are used for its extrema. This includes every possible target since growth along a loose triangle always uses such a pair. The Python program stores its own completed layers and partial results in tmp/triples_v1. It has been run through m=10. The row at m=13 is used for the orbit cross-check only. An independent build with -O2 and a fresh run through m=12 matched all the reported rows up to that size.

The rooted table is a cross-check. [Transfers.lean](Transfers.lean) checks the finite charge inequality when there is at most one exterior block and a separate small donor estimate. No Lean file checks the search or the completeness of its coverage.

## Additional checks, independent of the enumeration

- [check_closures.py](check_closures.py) compares both orders of closure growth and computes the exact number of witnesses for each tested size. It also checks the bound of $k-2$ nonextendible positive-slack partners per block. This test also checks the rooted incidence inequality and the root multiplicity in Proposition 6.6. The test corpus has 9,734 systems and 26,887 system-size pairs. In 6,383 tests the lower bound for the configuration count in Proposition 6.6 was positive.
- [check_components.py](check_components.py) checks the deletion identities of Section 7.5 by recomputing the components on the retained blocks, including singletons. The independent small examples test 3,549 deletions. The orbit audit above calls this check on its 2,117 additional nonnegative examples.
- [Peeling.lean](Peeling.lean) has five declarations for the deletion argument and finite counting inequality. Together with [Fans.lean](Fans.lean), [Finite.lean](Finite.lean), [Moments.lean](Moments.lean) and [Transfers.lean](Transfers.lean), it uses Lean 4.36.0 with Mathlib. Each file can be checked separately in a compatible Mathlib project. No file imports another file of the draft.
