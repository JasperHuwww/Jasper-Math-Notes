# Finite inputs for the two-colour argument

The primary calculation is [rooted.cpp](rooted.cpp). Only rows through 12 are used in [the paper](two.tex). The recursion takes a limit on the number of blocks, not on the number of vertices. For a fresh run, compile with a C++17 compiler and run in a directory with a fresh tmp subdirectory. For example, from this project directory one can use the following commands when tmp/reproduce does not yet exist.

~~~sh
mkdir -p tmp/reproduce/tmp
clang++ -O2 -Wall -Wextra -pedantic -std=c++17 rooted.cpp -o tmp/reproduce/rooted
cd tmp/reproduce
./rooted 12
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

The unlabelled audit [check_triples.py](check_triples.py) instead grows **all** uncovered pairs with a common neighbour. It canonicalizes the resulting triple systems by colour refinement and individualization. Only components involving every block are used for its extrema. This includes every possible target since growth along a loose triangle always uses such a pair. The Python program stores its own completed layers and partial results in tmp/triples_v1. It has been run through m=10. The extra row m=13 is an exploratory C++ calculation. It has no role in the current proof. An independent build with -O2 and a fresh run through m=12 matched all the reported rows up to that size.

The table is a computer-assisted part of the proof. [Transfers.lean](Transfers.lean) checks the finite charge inequality when there is at most one exterior block and a separate small donor estimate. No Lean file checks the search or the completeness of its coverage.
