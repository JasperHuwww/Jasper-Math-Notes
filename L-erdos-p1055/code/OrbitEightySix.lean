import OrbitChain
import Mathlib.Tactic.Primality
import Mathlib.Tactic.IntervalCases

/- Chermoni and Wroblewski's CC19 of the second kind (2014-03-23),
   https://primerecords.dk/Cunningham_Chain_records.htm, extended upward
   with 1224, 2670, 3990, 168. All primality certificates are local. -/
namespace OrbitChain.Witness

set_option maxHeartbeats 1500000
set_option maxRecDepth 4096

private theorem luc101 : Nat.Prime 101 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 5] }])

private theorem luc103 : Nat.Prime 103 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 3, 17] }])

private theorem luc113 : Nat.Prime 113 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 7] }])

private theorem luc131 : Nat.Prime 131 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 5, 13] }])

private theorem luc139 : Nat.Prime 139 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 23] }])

private theorem luc151 : Nat.Prime 151 := by
  primality (cert := .witnesses [
    .lucas { root := 6, primeFactors := [2, 3, 5] }])

private theorem luc179 : Nat.Prime 179 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 89] }])

private theorem luc197 : Nat.Prime 197 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 7] }])

private theorem luc229 : Nat.Prime 229 := by
  primality (cert := .witnesses [
    .lucas { root := 6, primeFactors := [2, 3, 19] }])

private theorem luc359 : Nat.Prime 359 := by
  primality (cert := .witnesses [
    .lucas { root := 7, primeFactors := [2, 179] }]) [luc179]

private theorem luc433 : Nat.Prime 433 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 3] }])

private theorem luc491 : Nat.Prime 491 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 5, 7] }])

private theorem luc541 : Nat.Prime 541 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 5] }])

private theorem luc619 : Nat.Prime 619 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 103] }]) [luc103]

private theorem luc677 : Nat.Prime 677 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 13] }])

private theorem luc719 : Nat.Prime 719 := by
  primality (cert := .witnesses [
    .lucas { root := 11, primeFactors := [2, 359] }]) [luc359]

private theorem luc809 : Nat.Prime 809 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 101] }]) [luc101]

private theorem luc983 : Nat.Prime 983 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 491] }]) [luc491]

private theorem luc1069 : Nat.Prime 1069 := by
  primality (cert := .witnesses [
    .lucas { root := 6, primeFactors := [2, 3, 89] }])

private theorem luc1103 : Nat.Prime 1103 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 19, 29] }])

private theorem luc1439 : Nat.Prime 1439 := by
  primality (cert := .witnesses [
    .lucas { root := 7, primeFactors := [2, 719] }]) [luc719]

private theorem luc1471 : Nat.Prime 1471 := by
  primality (cert := .witnesses [
    .lucas { root := 6, primeFactors := [2, 3, 5, 7] }])

private theorem luc1697 : Nat.Prime 1697 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 53] }])

private theorem luc1973 : Nat.Prime 1973 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 17, 29] }])

private theorem luc1979 : Nat.Prime 1979 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 23, 43] }])

private theorem luc2477 : Nat.Prime 2477 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 619] }]) [luc619]

private theorem luc2539 : Nat.Prime 2539 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 47] }])

private theorem luc3001 : Nat.Prime 3001 := by
  primality (cert := .witnesses [
    .lucas { root := 14, primeFactors := [2, 3, 5] }])

private theorem luc3727 : Nat.Prime 3727 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 3, 23] }])

private theorem luc4999 : Nat.Prime 4999 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 3, 7, 17] }])

private theorem luc5417 : Nat.Prime 5417 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 677] }]) [luc677]

private theorem luc6343 : Nat.Prime 6343 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 3, 7, 151] }]) [luc151]

private theorem luc6619 : Nat.Prime 6619 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 1103] }]) [luc1103]

private theorem luc6833 : Nat.Prime 6833 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 7, 61] }])

private theorem luc11471 : Nat.Prime 11471 := by
  primality (cert := .witnesses [
    .lucas { root := 11, primeFactors := [2, 5, 31, 37] }])

private theorem luc21673 : Nat.Prime 21673 := by
  primality (cert := .witnesses [
    .lucas { root := 10, primeFactors := [2, 3, 7, 43] }])

private theorem luc21737 : Nat.Prime 21737 := by
  primality (cert := .witnesses [
    .lucas { root := 6, primeFactors := [2, 11, 13, 19] }])

private theorem luc25373 : Nat.Prime 25373 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 6343] }]) [luc6343]

private theorem luc25801 : Nat.Prime 25801 := by
  primality (cert := .witnesses [
    .lucas { root := 7, primeFactors := [2, 3, 5, 43] }])

private theorem luc35521 : Nat.Prime 35521 := by
  primality (cert := .witnesses [
    .lucas { root := 7, primeFactors := [2, 3, 5, 37] }])

private theorem luc44587 : Nat.Prime 44587 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 3, 2477] }]) [luc2477]

private theorem luc75937 : Nat.Prime 75937 := by
  primality (cert := .witnesses [
    .lucas { root := 10, primeFactors := [2, 3, 7, 113] }]) [luc113]

private theorem luc126127 : Nat.Prime 126127 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 3, 7, 11, 13] }])

private theorem luc7202401 : Nat.Prime 7202401 := by
  primality (cert := .witnesses [
    .lucas { root := 7, primeFactors := [2, 3, 5, 3001] }]) [luc3001]

private theorem luc28985137 : Nat.Prime 28985137 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 3, 17, 35521] }]) [luc35521]

private theorem luc289851371 : Nat.Prime 289851371 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 5, 28985137] }]) [luc28985137]

private theorem luc579702743 : Nat.Prime 579702743 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 289851371] }]) [luc289851371]

private theorem luc2280736321 : Nat.Prime 2280736321 := by
  primality (cert := .witnesses [
    .lucas { root := 14, primeFactors := [2, 3, 5, 17, 29, 61, 79] }])

private theorem luc29112104843 : Nat.Prime 29112104843 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 43, 47, 7202401] }]) [luc7202401]

private theorem luc292401981043093 : Nat.Prime 292401981043093 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 3, 31, 29112104843] }]) [luc29112104843]

private theorem luc804987452623537 : Nat.Prime 804987452623537 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 3, 7, 13, 4999, 21673] }]) [luc4999, luc21673]

private theorem luc6432843582948047 : Nat.Prime 6432843582948047 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 11, 292401981043093] }]) [luc292401981043093]

private theorem luc51989128994727049 : Nat.Prime 51989128994727049 := by
  primality (cert := .witnesses [
    .lucas { root := 17, primeFactors := [2, 3, 139, 6833, 2280736321] }]) [luc139, luc6833, luc2280736321]

private theorem luc553224548133532043 : Nat.Prime 553224548133532043 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 43, 6432843582948047] }]) [luc6432843582948047]

private theorem luc593832776750573809 : Nat.Prime 593832776750573809 := by
  primality (cert := .witnesses [
    .lucas { root := 31, primeFactors := [2, 3, 7, 19, 67, 1069, 1471, 126127] }]) [luc1069, luc1471, luc126127]

private theorem luc28654333363587423053 : Nat.Prime 28654333363587423053 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 11, 809, 804987452623537] }]) [luc809, luc804987452623537]

private theorem luc2181162040991499614228417 : Nat.Prime 2181162040991499614228417 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 29, 1979, 593832776750573809] }]) [luc1979, luc593832776750573809]

private theorem luc79910197721667870187016101 : Nat.Prime 79910197721667870187016101 := by
  primality (cert := .witnesses [
    .lucas { root := 6, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc92978550031704439917974339 : Nat.Prime 92978550031704439917974339 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 23, 1439, 2539, 553224548133532043] }]) [luc1439, luc2539, luc553224548133532043]

private theorem luc158787771341558850034179599 : Nat.Prime 158787771341558850034179599 := by
  primality (cert := .witnesses [
    .lucas { root := 13, primeFactors := [2, 139, 433, 25373, 51989128994727049] }]) [luc139, luc433, luc25373, luc51989128994727049]

private theorem luc159820395443335740374032201 : Nat.Prime 159820395443335740374032201 := by
  primality (cert := .witnesses [
    .lucas { root := 17, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc319640790886671480748064401 : Nat.Prime 319640790886671480748064401 := by
  primality (cert := .witnesses [
    .lucas { root := 7, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc639281581773342961496128801 : Nat.Prime 639281581773342961496128801 := by
  primality (cert := .witnesses [
    .lucas { root := 29, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc998972214774106823316614987 : Nat.Prime 998972214774106823316614987 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 229, 2181162040991499614228417] }]) [luc229, luc2181162040991499614228417]

private theorem luc1278563163546685922992257601 : Nat.Prime 1278563163546685922992257601 := by
  primality (cert := .witnesses [
    .lucas { root := 7, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc2557126327093371845984515201 : Nat.Prime 2557126327093371845984515201 := by
  primality (cert := .witnesses [
    .lucas { root := 14, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc5114252654186743691969030401 : Nat.Prime 5114252654186743691969030401 := by
  primality (cert := .witnesses [
    .lucas { root := 46, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc10228505308373487383938060801 : Nat.Prime 10228505308373487383938060801 := by
  primality (cert := .witnesses [
    .lucas { root := 28, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc20457010616746974767876121601 : Nat.Prime 20457010616746974767876121601 := by
  primality (cert := .witnesses [
    .lucas { root := 14, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc40914021233493949535752243201 : Nat.Prime 40914021233493949535752243201 := by
  primality (cert := .witnesses [
    .lucas { root := 46, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc81828042466987899071504486401 : Nat.Prime 81828042466987899071504486401 := by
  primality (cert := .witnesses [
    .lucas { root := 7, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc163656084933975798143008972801 : Nat.Prime 163656084933975798143008972801 := by
  primality (cert := .witnesses [
    .lucas { root := 28, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc327312169867951596286017945601 : Nat.Prime 327312169867951596286017945601 := by
  primality (cert := .witnesses [
    .lucas { root := 17, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc654624339735903192572035891201 : Nat.Prime 654624339735903192572035891201 := by
  primality (cert := .witnesses [
    .lucas { root := 21, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc1309248679471806385144071782401 : Nat.Prime 1309248679471806385144071782401 := by
  primality (cert := .witnesses [
    .lucas { root := 21, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc2618497358943612770288143564801 : Nat.Prime 2618497358943612770288143564801 := by
  primality (cert := .witnesses [
    .lucas { root := 61, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc5236994717887225540576287129601 : Nat.Prime 5236994717887225540576287129601 := by
  primality (cert := .witnesses [
    .lucas { root := 71, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc10473989435774451081152574259201 : Nat.Prime 10473989435774451081152574259201 := by
  primality (cert := .witnesses [
    .lucas { root := 14, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc20947978871548902162305148518401 : Nat.Prime 20947978871548902162305148518401 := by
  primality (cert := .witnesses [
    .lucas { root := 17, primeFactors := [2, 3, 5, 11, 13, 19, 73, 197, 541, 21737, 579702743] }]) [luc197, luc541, luc21737, luc579702743]

private theorem luc65098222616898881748512610202031 : Nat.Prime 65098222616898881748512610202031 := by
  primality (cert := .witnesses [
    .lucas { root := 11, primeFactors := [2, 5, 11, 3727, 158787771341558850034179599] }]) [luc3727, luc158787771341558850034179599]

private theorem luc25640326138775856246661501786522823 : Nat.Prime 25640326138775856246661501786522823 := by
  primality (cert := .witnesses [
    .lucas { root := 5, primeFactors := [2, 13, 75937, 998972214774106823316614987] }]) [luc75937, luc998972214774106823316614987]

private theorem luc2000256582874601139012723743921065433 : Nat.Prime 2000256582874601139012723743921065433 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 7, 19, 131, 1697, 6619, 44587, 28654333363587423053] }]) [luc131, luc1697, luc6619, luc44587, luc28654333363587423053]

private theorem luc68459670790531536178586209770015937409 : Nat.Prime 68459670790531536178586209770015937409 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 113, 1973, 25801, 92978550031704439917974339] }]) [luc113, luc1973, luc25801, luc92978550031704439917974339]

private theorem luc400051316574920227802544748784213086601 : Nat.Prime 400051316574920227802544748784213086601 := by
  primality (cert := .witnesses [
    .lucas { root := 3, primeFactors := [2, 5, 2000256582874601139012723743921065433] }]) [luc2000256582874601139012723743921065433]

private theorem luc273154086454220829352558976982363590261909 : Nat.Prime 273154086454220829352558976982363590261909 := by
  primality (cert := .witnesses [
    .lucas { root := 2, primeFactors := [2, 197, 983, 5417, 65098222616898881748512610202031] }]) [luc197, luc983, luc5417, luc65098222616898881748512610202031]

private theorem luc45889886524309099331229908133037083164000711 : Nat.Prime 45889886524309099331229908133037083164000711 := by
  primality (cert := .witnesses [
    .lucas { root := 22, primeFactors := [2, 5, 11471, 400051316574920227802544748784213086601] }]) [luc11471, luc400051316574920227802544748784213086601]

def vertex86 (i : ℕ) : ℕ :=
  [45889886524309099331229908133037083164000711,
   273154086454220829352558976982363590261909,
   68459670790531536178586209770015937409,
   25640326138775856246661501786522823,
   20947978871548902162305148518401,
   10473989435774451081152574259201,
   5236994717887225540576287129601,
   2618497358943612770288143564801,
   1309248679471806385144071782401,
   654624339735903192572035891201,
   327312169867951596286017945601,
   163656084933975798143008972801,
   81828042466987899071504486401,
   40914021233493949535752243201,
   20457010616746974767876121601,
   10228505308373487383938060801,
   5114252654186743691969030401,
   2557126327093371845984515201,
   1278563163546685922992257601,
   639281581773342961496128801,
   319640790886671480748064401,
   159820395443335740374032201,
   79910197721667870187016101][i]?.getD 0

def ratio86 (i : ℕ) : ℕ :=
  [168, 3990, 2670, 1224, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2][i]?.getD 0

theorem primes86 (i : ℕ) (hi : i ≤ 22) : (vertex86 i).Prime := by
  interval_cases i
  · exact luc45889886524309099331229908133037083164000711
  · exact luc273154086454220829352558976982363590261909
  · exact luc68459670790531536178586209770015937409
  · exact luc25640326138775856246661501786522823
  · exact luc20947978871548902162305148518401
  · exact luc10473989435774451081152574259201
  · exact luc5236994717887225540576287129601
  · exact luc2618497358943612770288143564801
  · exact luc1309248679471806385144071782401
  · exact luc654624339735903192572035891201
  · exact luc327312169867951596286017945601
  · exact luc163656084933975798143008972801
  · exact luc81828042466987899071504486401
  · exact luc40914021233493949535752243201
  · exact luc20457010616746974767876121601
  · exact luc10228505308373487383938060801
  · exact luc5114252654186743691969030401
  · exact luc2557126327093371845984515201
  · exact luc1278563163546685922992257601
  · exact luc639281581773342961496128801
  · exact luc319640790886671480748064401
  · exact luc159820395443335740374032201
  · exact luc79910197721667870187016101

theorem instance86 : Uncovered (2^86) (2^86) 22 79910197721667870187016101
    574268213978726400 574266025109765689 := by
  have he (i : ℕ) (hi : i < 22) :
      2 ∣ ratio86 i ∧ 2 ≤ ratio86 i ∧ vertex86 i+1 = ratio86 i*vertex86 (i+1) := by
    interval_cases i <;> decide
  have hl (i : ℕ) (hi : i ≤ 22) : 2^86 < vertex86 i := by
    interval_cases i <;> decide
  have hD : (∏ i ∈ Finset.range 22, ratio86 i) = 574268213978726400 := by
    norm_num [Finset.prod_range_succ, ratio86]
  have hcp (i : ℕ) (hi : i ≤ 22) : (vertex86 i).Coprime (∏ j ∈ Finset.range 22, ratio86 j) := by
    rw [hD]
    apply (primes86 i hi).coprime_iff_not_dvd.mpr
    intro hd
    exact (hl i hi).not_ge ((Nat.le_of_dvd (by decide) hd).trans (by decide))
  have hr (i : ℕ) (hi : i ≤ 22) := rough_of_prime (hl i hi) (primes86 i hi)
  have ht := (exact_of_rough vertex86 vertex86 ratio86 (b := 79910197721667870187016101) rfl
    (primes86 22 le_rfl) (by decide) (by decide) he (by rw [hD]; decide) hcp hr
    (fun i hi => (he i hi).2.2) hr).2
  rw [hD] at ht
  exact ht

theorem miss86 : Miss (2^86) 22 79910197721667870187016101 := ⟨_,_,instance86⟩

theorem threshold_ge_87 {m₀ : ℕ}
    (h : ∀ m ≥ m₀, ∀ s b : ℕ, 2 ≤ s → m ≤ 4*1*s → ¬ Miss (2^m) s b) :
    87 ≤ m₀ := by
  by_contra! hlt
  exact h 86 (by omega) 22 79910197721667870187016101 (by decide) (by decide) miss86

#print axioms primes86
#print axioms instance86
#print axioms miss86
#print axioms threshold_ge_87
end OrbitChain.Witness
