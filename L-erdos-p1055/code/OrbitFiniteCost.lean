import OrbitMarked
import OrbitGrowth
/- Two-sided spacing with optimized, kernel-checked finite costs.

Reproduction of the finite data (no external inputs are needed to check it):
I(0)=I(1)=H(0)=H(1)=0. For w=2,...,255 in order, put
  I(w)=max_{a+b=w, a,b>0} [I(a)+I(b)+min(H(a),H(b))].
For w=2,3 put H(w)=2, using no_return. Otherwise take the shortest
prefix of the sorted sweep primes from OrbitSweepTable (including 2)
whose product is ≥ 2^(I(w)+2w+1). Put H(w)=last prime minus 2.
Rows hold newly added primes for each w starting at 4. Each packed
integer is the sum of its entries times 2^(16*w). The kernel verifies
all needed inequalities and certificates, independently of optimality. -/
namespace OrbitChain.Spacing.FiniteCost
open OrbitChain.Contact

variable {i j k a b n w : ℕ} {L : ℕ → ℕ} {c : ℕ → ℕ → ℕ}

-- Nonnegative entries encoded in base 65536. Only the checked inequalities matter.
def I (w : ℕ) := (329181216590047792421609434025582777230550697446334508619309093325790387734656922999446367701664030343743307278746437644823053907182638900056108856208940881202162447553967615894645911891210225535812582151116921162751802795100138049057221782535694704323276491070306274073423320391328244493898366395664560242983622579245025475276962821197742211031210264072572131653614773510022072562480950266563706594361621898375568220698226868554329004284966361437483993265131165619323143636101679183849257210723752193067075179947889946845353577122595261211679954211341237433584127935034826285462298855326111972252755415901039369364886174503149910943225319307215301981094786346599592995746628516988016295275054312152454005460933698089659439389245519106994947750099406930298649573526983931897336039426344363739696934275842828735977613131776552692284945085267471940255070134083037964404463860266361390043824095304368092820556399229031446623813806313612930569060557367465485048757164827085845552626204637030463562079920218790324666873253076883997550490495528534890743451006208740586118430257153376664594195214361593413328854778330201616494527165190208909055334298619700755021329321446944208963376347272417849857814615474961229435468714030988231111081984 >>> (16*w)) % 65536
def H (w : ℕ) := (629437962070001735374031737443508094335066915526375627871185034802191971177092315667655071831156269733402017822499876398503488211630497720396477625789618569689563462909174110499311066632525613764088817361098973804103088029385382939907062208988587288064505436398769998579078924975920945071143849379057167778067093318926345815299305737482611072333840214470705051058158885895994720861261860083049161827353546555848566456527241639521897874489437373069519943735689758527875117089630796172099654759276948298442558488258686226555367441840678133390889755082614439110783754635841111585234609489387814651192153202214743433475599266183485819971852091287677282953410536669863746155854833206685840090077309124536449802118669300429866201730510482056422252988411013022278261672673147032036976038292300400207182372826710363697997567236534684951962463308861067889753782742366504785390826759441552459588502173577149256340915310582539234784373193660590369209715965868825236977656788814928569557291843528406109942156448444570758801051020594452199907904544231570398778807554245518405654437668176840342898438713962957830450312287937694854727842895496432576538908543561555632781135807991500584929786106115332771607301002511612457754320655611898892889620480 >>> (16*w)) % 65536
def T (w : ℕ) := I w + H w

set_option maxHeartbeats 8000000
set_option maxRecDepth 8192

theorem steps : ((List.range 255).all fun i =>
    decide (I i ≤ I (i+1) ∧ H i ≤ H (i+1))) = true := by decide +kernel

theorem joins : ((List.range 256).all fun w =>
    (List.range (w+1)).all fun a =>
      decide (I a + I (w-a) + min (H a) (H (w-a)) ≤ I w)) = true := by decide +kernel

theorem mono (hab : a ≤ b) (hb : b ≤ 255) : I a ≤ I b ∧ H a ≤ H b := by
  induction b,hab using Nat.le_induction with
  | base => exact ⟨le_rfl,le_rfl⟩
  | succ b hab ih =>
    have h := List.all_eq_true.mp steps b (List.mem_range.mpr (by omega))
    simp only [decide_eq_true_eq] at h
    obtain ⟨h1,h2⟩ := ih (by omega)
    exact ⟨h1.trans h.1,h2.trans h.2⟩

theorem combine (hab : a+b ≤ w) (hw : w ≤ 255) :
    I a + I b + min (H a) (H b) ≤ I w ∧ T a + T b ≤ T w := by
  have he := List.all_eq_true.mp (List.all_eq_true.mp joins (a+b)
    (List.mem_range.mpr (by omega))) a (List.mem_range.mpr (by omega))
  simp only [decide_eq_true_eq, Nat.add_sub_cancel_left] at he
  have hh := (mono hab hw).1
  have ha := (mono (by omega : a ≤ w) hw).2
  have hb := (mono (by omega : b ≤ w) hw).2
  unfold T
  omega

def validate (w lo Q : ℕ) : List (List ℕ) → Bool
  | [] => true
  | l :: ls =>
    let hi := H w+2
    let P := Q*l.prod
    decide (lo ≤ hi) && decide l.Nodup &&
      (l.all fun p => decide (lo < p ∧ p ≤ hi) && test p) &&
      decide (2^(I w+2*w+1) ≤ P) && validate (w+1) hi P ls

theorem validate_sound {w lo Q t : ℕ} {ls : List (List ℕ)} (h : validate w lo Q ls = true)
    (hp : Pool lo Q) (hl : w ≤ t) (hu : t < w+ls.length) :
    ∃ S : Finset ℕ, (∀ p ∈ S, p.Prime ∧ p ≤ H t+2 ∧ Sweep p) ∧
      2^(I t+2*t+1) ≤ ∏ p ∈ S, p := by
  induction ls generalizing w lo Q with
  | nil => simp at hu;omega
  | cons l ls ih =>
    simp only [validate,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true] at h
    obtain ⟨⟨⟨⟨hle,hn⟩,ht⟩,hq⟩,hnext⟩ := h
    have pool : Pool (H w+2) (Q*l.prod) := by
      obtain ⟨S,hS,he⟩ := hp
      refine ⟨S ∪ l.toFinset,?_,?_⟩
      · intro p hmem
        rcases Finset.mem_union.mp hmem with hm|hm
        · obtain ⟨h1,h2,h3⟩ := hS p hm
          exact ⟨h1,h2.trans hle,h3⟩
        · obtain ⟨⟨_,h2⟩,hh⟩ := ht p (List.mem_toFinset.mp hm)
          obtain ⟨h1,h3⟩ := test_sound hh
          exact ⟨h1,h2,h3⟩
      · have hd : Disjoint S l.toFinset := by
          apply Finset.disjoint_left.mpr
          intro p h1 h2
          exact (ht p (List.mem_toFinset.mp h2)).1.1.not_ge (hS p h1).2.1
        rw [Finset.prod_union hd,← he,List.prod_toFinset _ hn]
        simp
    rcases hl.eq_or_lt with rfl|hlt
    · obtain ⟨S,hS,he⟩ := pool
      exact ⟨S,hS,he ▸ hq⟩
    · simp only [List.length_cons] at hu
      exact ih hnext pool hlt (by omega)

private def rows : List (List ℕ) :=
  [[2,3,5,11,13],
   [19],
   [29],
   [],
   [37,53],
   [59],
   [61],
   [67],
   [83,101],
   [],
   [107,131],
   [139],
   [149,163,173,179,181],
   [],
   [197],
   [211],
   [227],
   [269],
   [293],
   [317,347],
   [349,373,379,389,419],
   [421],
   [443],
   [],
   [461,467,491,509,523],
   [],
   [541,547,557,563],
   [587],
   [613,619,653,659,661,677,701,709,757],
   [],
   [773],
   [787],
   [797,821],
   [],
   [827,829,853],
   [859],
   [877,883,907],
   [],
   [941,947,1019,1061,1091],
   [1109],
   [1117,1123,1171,1187],
   [1213,1229],
   [1237,1259,1277,1283,1291],
   [1301,1307,1373,1381],
   [1427,1451,1453,1483,1493,1499,1523,1531,1549,1571,1619,1621],
   [],
   [1637],
   [1667],
   [1669,1693,1733],
   [1741],
   [1747,1787,1861],
   [1867],
   [1877,1901,1907,1931,1949,1973,1979,1987,1997,2027],
   [2029],
   [2053,2069,2083],
   [2099],
   [2131,2141,2213,2221,2237,2243,2267],
   [],
   [2269,2293,2309,2333,2339,2357,2371],
   [2389,2437,2459],
   [2467,2477,2531,2539,2549,2557,2579,2621,2659,2677,2683,2693,2699,2707,2741,2789,2797,2803,2819,2837,2843,2851],
   [],
   [2861],
   [2909],
   [2939],
   [2957],
   [2963,3011],
   [3019],
   [3037,3067,3083,3187,3203],
   [],
   [3253,3299],
   [3307],
   [3323,3347,3371,3413,3461],
   [],
   [3467,3469,3491,3499],
   [3517,3533,3539,3547],
   [3557,3571,3581,3613,3637,3643,3659,3677,3691,3701],
   [],
   [3709,3733],
   [3779,3797],
   [3803,3851,3853,3877,3907,3917,3923,3931,3947,3989,4003,4013,4019,4021],
   [],
   [4091,4093,4099],
   [4133,4139,4157],
   [4219,4229,4243,4253,4259,4261,4283,4349,4357],
   [4363,4373],
   [4397,4451,4483,4493,4507,4517],
   [4547,4603,4621],
   [4637,4691,4723,4787,4789,4813,4877,4933,4957],
   [4973,4987,5003,5011,5051],
   [5059,5077,5099,5107,5147,5171,5179,5189,5227,5261,5309],
   [5333,5387,5443,5477,5483,5501,5507,5557,5563],
   [5573,5651,5659,5683,5693,5701,5717,5741,5749,5779,5813,5827,5843,5851,5869,5923,5939,5987,6011,6029,6053,6067,6101,6131,6173,6197,6203,6211,6229],
   [],
   [6269],
   [6277],
   [6299,6317,6323],
   [],
   [6373,6379,6389],
   [6397,6469],
   [6491,6547,6619,6637,6653,6659,6691,6701],
   [6709],
   [6733,6763],
   [6779,6781],
   [6803,6827,6829,6869,6883,6899,6907,6917,6947,6949,6971,7013],
   [],
   [7019,7027,7043,7069,7109,7187,7211,7219,7229],
   [7237,7243],
   [7253,7283,7307,7331,7349,7411,7451,7459,7477,7499,7507,7517,7523,7541,7547,7549,7573,7589,7603,7621,7643],
   [],
   [7669,7691,7717],
   [7757],
   [7789,7829,7853,7877,7883,7901],
   [7907],
   [7933,7949,8053,8069,8093,8117],
   [8123,8147],
   [8171,8179,8219,8221,8237,8243,8269,8291,8293,8363,8387,8429,8443,8467,8539,8563,8573,8597,8627],
   [],
   [8669,8677,8693,8699,8731,8741,8747],
   [8803,8819],
   [8821,8837,8861,8867,8923,8933,8963,8971,9011,9029,9059,9173,9181,9203,9221,9227,9283,9293,9323],
   [],
   [9341,9349,9371,9397,9419,9421,9437,9467,9491,9533,9539,9547,9587,9613],
   [9619,9629,9643,9661,9677,9733,9749,9803,9851],
   [9859,9883,9901,9907,9923,9941,9949,10037,10067,10069,10091,10093,10099,10133,10139,10141,10163,10181,10253,10259,10267,10301,10331,10357,10427,10459,10477,10499,10501,10589,10613,10667,10691,10709,10723,10733,10789,10837,10853,10859,10861,10867,10883,10891,10909,10949,10973,10979],
   [],
   [10987],
   [],
   [11003],
   [11027],
   [11069,11083,11093,11131],
   [11171],
   [11197,11213,11261,11317],
   [],
   [11437,11443],
   [11483,11549],
   [11579,11587,11621,11677,11699],
   [11717,11779],
   [11789,11813,11821,11827],
   [11867,11909],
   [11933,11939,11981,11987,12011,12043,12107,12149,12157,12197,12203,12211,12227,12251,12253,12269,12277],
   [12301],
   [12323],
   [12347],
   [12373,12379,12413,12437,12491,12539,12547,12589],
   [12611],
   [12613,12619,12637,12653],
   [12659],
   [12739,12757,12763,12781,12821,12829,12899,12907,12917,12923,12941,12979,13037,13043,13109],
   [13147],
   [13163,13187,13229],
   [13291,13331,13339,13397],
   [13411,13451,13469,13477,13523,13613,13619,13627],
   [13691],
   [13709,13723,13757,13763,13829,13859],
   [13877,13883,13901,13907,13931,13933,13997],
   [14011,14051,14107,14173,14221,14243,14341,14387,14389,14411,14419,14461,14533,14549,14557,14621,14627,14629,14653,14669,14699],
   [],
   [14717],
   [14723,14741,14747,14771],
   [14797,14813,14821,14827,14843,14851,14867,14869,14891],
   [],
   [14923,14939,14947,14957],
   [15013,15053,15061,15077,15083,15091],
   [15101,15107,15131,15139,15149,15173,15187,15227,15259,15269,15299,15331,15349,15373,15413,15427,15443,15461,15581,15629,15661,15667,15683,15731,15739,15749,15773,15787],
   [],
   [15797,15803,15859],
   [15907,15923],
   [15971,16067,16069,16139,16187,16189,16229,16253],
   [16301],
   [16333,16339,16349,16363,16381,16421,16427],
   [16453,16477,16493,16547,16573,16603,16619],
   [16651,16693,16747,16763,16787,16829,16843,16883,16901,16931,16963,16979,16981,17011,17021,17027,17053,17077,17093,17099,17123,17189],
   [17203],
   [17299,17317,17333,17387,17389,17443],
   [17477,17483,17509],
   [17573,17579,17597,17627,17669,17747,17749,17789,17827,17837,17851,17891,17909,17923,17939,17957,17981,17989],
   [18013],
   [18043,18059,18077,18149,18181,18229,18251,18269,18413],
   [18427,18443,18461,18493,18587,18637,18701,18731],
   [18749,18757,18773,18787,18859,18869,18899,18917,18947,18973,18979,19013,19037,19051,19069,19139,19141,19157,19163,19181,19219,19237,19259,19301,19333,19373,19379,19387,19403,19427,19469,19483],
   [19501,19507,19541,19571],
   [19597,19603,19661,19709,19717,19739,19763,19813,19853,19867],
   [19891,19949,19963,19973,19979,19997,20029,20051,20107],
   [20117,20123,20149,20173,20219,20261,20269,20323,20341,20357,20443,20477,20507,20509,20533,20549,20611,20627,20693,20717,20731,20749,20771,20773,20789,20899,20939],
   [20963,20981,21011,21013,21019,21059,21067,21101,21107],
   [21139,21157,21163,21179,21187,21211,21221,21227,21269,21317,21341,21347,21379,21397,21419,21467,21491,21493,21523,21557,21563,21587,21589,21611,21613,21661],
   [21683,21701,21739,21773,21803,21821,21859,21893,22003,22013,22037,22067,22091,22109,22123,22133,22157,22171,22189,22229,22259,22277,22283,22307,22349],
   [22397,22469,22483,22501,22531,22549,22613,22619,22621,22637,22643,22669,22691,22709,22717,22739,22787,22853,22859,22861,22877,22901,22973,23003,23021,23027,23029,23053,23099,23117,23189,23197,23251,23333,23339,23357,23371,23459,23509,23531,23539,23549,23563,23603,23627,23629,23669,23741,23747,23789,23813,23819,23827,23869,23899,23909,23917,23957,24019,24029,24043,24077,24083,24107,24109,24179,24197,24203,24229,24317],
   [],
   [24371],
   [24379],
   [24413,24419,24443],
   [],
   [24499,24509,24533],
   [24547],
   [24659,24677,24683,24691,24709,24733,24749],
   [24763],
   [24781,24821,24851],
   [24859],
   [24907,24917,24923,24971,24979,24989,25013,25037,25147],
   [25163],
   [25189,25219,25229,25237,25243,25253,25307,25349],
   [25357,25373],
   [25453,25469,25523,25541,25579,25589,25603,25643,25667,25693,25717,25733,25747,25771,25867,25931,25933,25997,26003,26021,26053,26099,26107],
   [26141],
   [26171,26189],
   [26237],
   [26251,26261,26267,26309,26339,26357,26387,26459,26501,26539],
   [26557],
   [26573,26597,26627,26669,26683,26693,26699,26717],
   [26723],
   [26813,26821,26861,26947,26987,27011,27043,27059,27061,27067,27077,27091,27107,27179,27197,27253,27259,27299,27397,27437,27509,27539,27581,27611,27653,27701],
   [],
   [27733,27773,27779,27803,27827,27851,27893,27901],
   [27917],
   [27941,27947,28019,28027,28051,28099,28109,28123,28163,28181,28211,28229,28277,28283,28307,28309,28349,28387,28411,28429,28477,28493],
   [28499],
   [28517,28541,28547,28549,28571,28573,28579,28597,28603,28619,28643,28661,28723,28771,28813,28837,28843,28859,28909],
   [28933,28949],
   [28979,29021,29027,29059,29077,29101,29123,29131,29147,29173,29221,29243,29251,29333,29339,29363,29387,29389,29411,29429,29437,29443,29453,29483,29501,29531,29573,29587,29669,29717,29723,29741,29789,29837,29851,29867,29917,29989,30011,30013,30029,30059,30109,30139,30181],
   [],
   [30197,30203,30211],
   [30253],
   [30293,30307,30323,30341,30347,30389],
   [30467],
   [30469,30491,30509,30517,30539,30557],
   [30637,30643,30661],
   [30677,30707,30763,30781,30803,30829,30851,30853,30859,30869,30893,30931,30941,30971,31013,31019],
   [],
   [31069,31091,31139,31147,31181,31253],
   [31259,31267],
   [31277,31307,31357,31379,31387,31397,31469,31517,31531,31547,31643,31667,31699,31859,31883,31891,31907,31957],
   [31963,31973],
   [32003,32027,32029,32059,32069,32077,32083,32099,32117,32141,32189,32203,32213,32237,32261,32309],
   [32323,32341,32363,32371],
   [32381,32411,32443,32467,32491,32507,32531,32533,32563,32573,32587,32603,32653,32693,32717,32749,32771,32789,32797,32843,32909,32917,32933,32939,32941,32987,33029,33037,33053,33083,33107,33149,33179,33203,33211,33301,33317,33347,33349,33413,33427,33469,33493,33533,33547,33563,33581,33589],
   [],
   [33619,33629,33637,33739,33749,33757],
   [33773,33827],
   [33829,33851,33893,33923,33931,33941,33997,34019,34061,34123,34141,34157,34171,34211,34213,34253],
   [34259],
   [34261,34267,34283,34403,34421,34429,34483,34499,34549,34589,34603,34613,34651],
   [34667,34747,34757,34763,34781,34819,34843],
   [34877,34883,34939,34949,34963,34981,35027,35051,35053,35069,35083,35099,35107,35117,35141,35149,35171,35227,35267,35291,35339,35363,35419,35507,35509,35533,35573,35597,35603,35677,35731,35747,35797,35837,35851,35899,35923,35933,35963,36011,36013,36037,36061,36083,36107,36109,36131,36229,36251],
   [36269],
   [36277,36293,36299,36307,36341,36373,36467,36469,36493,36523,36563,36571],
   [36587,36629,36653,36677,36683,36691,36709,36739],
   [36749,36779,36781,36787,36821,36877,36899,36901,36923,36931,36947,36973,36997,37003,37013,37019,37061,37117,37139,37181,37189,37243,37253,37277,37307,37379,37397,37483,37493,37501,37517,37547,37549,37571,37579,37589,37619,37643,37693,37781,37813,37853],
   [],
   [37861,37907,37957,37963,37997,38011,38069,38189,38197,38219,38237,38261,38299,38317,38333,38453,38459,38501,38557,38603,38629,38651,38653,38669,38693,38699,38707,38723,38747,38749,38821],
   [38867,38891,38923,38933,38971,39019,39043,39107,39163,39227,39229,39251,39293,39317,39323,39341,39371,39397,39419,39443,39451,39461,39499]]

private theorem certified : validate 4 0 1 rows = true := by decide +kernel

theorem stock (hl : 4 ≤ w) (hu : w ≤ 255) :
    ∃ S : Finset ℕ, (∀ p ∈ S, p.Prime ∧ p ≤ H w+2 ∧ Sweep p) ∧
      2^(I w+2*w+1) ≤ ∏ p ∈ S, p := by
  have he : rows.length = 252 := by decide +kernel
  exact validate_sound certified ⟨∅,by simp, by simp⟩ hl (by omega)

def next (j t : ℕ) := (2*j*t+2*(j-1)) % 15

theorem next_mod {x d : ℕ} (hx : 1 ≤ x) (hd : 1 ≤ d) :
    (2*d*x-1-1) % 15 = next d ((x-1)%15) := by
  have he : 2*d*x-1-1 = 2*d*(x-1)+2*(d-1) := by
    rw [Nat.mul_sub, Nat.mul_one,Nat.mul_sub,Nat.mul_one]
    have := Nat.le_mul_of_pos_right (2*d) hx
    omega
  rw [he,next,Nat.add_mod (2*d*((x-1)%15)),Nat.mul_mod (2*d) ((x-1)%15),
    Nat.mod_mod,Nat.add_mod (2*d*(x-1)),Nat.mul_mod (2*d) (x-1)]

theorem short_test :
    ∀ a b c : Fin 16, 2 ≤ a.val → 1 ≤ b.val → 1 ≤ c.val → a.val*b.val*c.val < 16 →
      next c.val (next b.val (next a.val 0)) ≠ 0 := by decide +kernel

theorem no_return {x y m e : ℕ} (h : Across x m e y) (hx : 1 ≤ x)
    (hx' : 15 ∣ x-1) (hy' : 15 ∣ y-1) (hm : m ≤ 3) (he : e < 16) : False := by
  have pad {y : ℕ} (hy : 1 ≤ y) (hy' : 15 ∣ y-1) : 15 ∣ 2*1*y-1-1 := by
    rw [Nat.dvd_iff_mod_eq_zero,next_mod hy le_rfl,Nat.dvd_iff_mod_eq_zero.mp hy']
    decide
  have pos {x m e y : ℕ} (h : Across x m e y) (hx : 1 ≤ x) : 1 ≤ y := by
    obtain ⟨_,_,z,hz,_,_,hp⟩ := affine hx h
    omega
  have long {x y e : ℕ} (h : Across x 3 e y) (hx : 1 ≤ x)
      (hx' : 15 ∣ x-1) (hy' : 15 ∣ y-1) (he : e < 16) : False := by
    cases h with
    | @step c _ _ _ hc h2 =>
      cases h2 with
      | @step b _ _ _ hb h1 =>
        cases h1 with
        | step _ h0 => have := (affine hx h0).1;omega
        | @start a ha =>

          rename_i a
          have ha' := Nat.le_mul_of_pos_right a hb
          have hb' := Nat.le_mul_of_pos_left b (by omega : 0 < a)
          have hc' := Nat.le_mul_of_pos_right (a*b) hc
          have hd' := Nat.le_mul_of_pos_left c (by omega : 0 < a*b)
          have hy1 : 1 ≤ 2*a*x-1 := by have := Nat.le_mul_of_pos_right (2*a) hx;omega
          have hy2 : 1 ≤ 2*b*(2*a*x-1)-1 := by have := Nat.le_mul_of_pos_right (2*b) hy1;omega
          rw [Nat.dvd_iff_mod_eq_zero,next_mod hy2 hc,next_mod hy1 hb,
            next_mod hx (by omega),Nat.dvd_iff_mod_eq_zero.mp hx'] at hy'
          exact short_test ⟨a,by omega⟩ ⟨b,by omega⟩ ⟨c,by omega⟩ ha hb hc he hy'
  have hl := (affine hx h).1
  interval_cases m
  · have h2 := Across.step (d:=1) le_rfl h
    exact long (Across.step (d:=1) le_rfl h2) hx hx' (pad (pos h2 hx) (pad (pos h hx) hy')) (by simpa)
  · exact long (Across.step (d:=1) le_rfl h) hx hx' (pad (pos h hx) hy') (by simpa)
  · exact long h hx hx' hy' he

theorem fifteen {l x : ℕ} (h : Pure l x) (hl : 2 < l) : 15 ∣ x-1 := by
  have hh := pure_three h (by omega)
  have he := large (w:=1) h (by simpa)
  have hf : 5 ∣ x-1 := sweep_dvd (by decide) he (by decide +kernel) (by omega) h.2
  omega

theorem bound_pair {x y a b r E : ℕ}
    (hx : x = 1 ∨ Pure a x) (hy : Pure b y) (hr : 1 ≤ r) (hr' : r ≤ w) (hw : w ≤ 255)
    (hE : E < 2^(w+1)) (h : Across (1+2^a*(x-1)) (r+k) E y)
    (ht : k ≤ I w) : min a b ≤ H w := by
  by_contra! hn
  by_cases hh : w = 1
  · subst w
    have hc : H 1 = 0 := by decide +kernel
    have hb : I 1 = 0 := by decide +kernel
    have hd : 3 ∣ x-1 := by
      rcases hx with rfl|hx
      · simp
      exact pure_three hx (by omega)
    have hd' := pure_three hy (by omega)
    have h3 : 3 ∣ 1+2^a*(x-1)-1 := by rw [Nat.add_sub_cancel_left];exact dvd_mul_of_dvd_right hd _
    obtain ⟨z,hz,_,he,hz'⟩ := jump (by omega) h h3 hd'
    have h1 := he (by omega)
    omega
  by_cases hl : w ≤ 3
  · have hc : 2 ≤ H w := le_trans (by decide +kernel : 2 ≤ H 2) (mono (by omega) hw).2
    have hb : I w ≤ 0 := (mono hl (by decide)).1.trans (by decide +kernel)
    have hd : 15 ∣ x-1 := by
      rcases hx with rfl|hx
      · simp
      exact fifteen hx (by omega)
    have h3 : 15 ∣ 1+2^a*(x-1)-1 := by rw [Nat.add_sub_cancel_left];exact dvd_mul_of_dvd_right hd _
    exact no_return h (by omega) h3 (fifteen hy (by omega)) (by omega)
      (hE.trans_le (Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : w+1 ≤ 4)))
  obtain ⟨S,hS,hQ⟩ := stock (by omega : 4 ≤ w) hw
  have hv {x a : ℕ} (hx : Pure a x) (ha : H w < a) : (∏ p ∈ S, p) ∣ x-1 := by
    apply sweep_product S _ hx.2
    intro p hp
    obtain ⟨h1,h2,h3⟩ := hS p hp
    have := fermat hx
    exact ⟨h1,by omega,by omega,h3⟩
  have hd : (∏ p ∈ S, p) ∣ 1+2^a*(x-1)-1 := by
    rw [Nat.add_sub_cancel_left]
    rcases hx with rfl|hx
    · simp
    exact dvd_mul_of_dvd_right (hv hx (by omega)) _
  obtain ⟨z,hz,hz',_,hz''⟩ := jump (by omega) h hd (hv hy (by omega))
  have h1 := hQ.trans (Nat.le_of_dvd hz hz'')
  have h2 := Nat.mul_lt_mul_of_pos_left hE (Nat.two_pow_pos (r+k))
  rw [← pow_add] at h2
  exact (h1.trans_lt (hz'.trans h2)).not_ge
    (Nat.pow_le_pow_right (by decide) (by omega))

structure Rules (n : ℕ) (L : ℕ → ℕ) (c : ℕ → ℕ → ℕ) : Prop where
  limit : ∀ i j, i < j → j ≤ n → c i j ≤ 255
  positive : ∀ i j, i < j → j ≤ n → 1 ≤ c i j
  combine : ∀ i k j, i < k → k < j → j ≤ n → c i k + c k j ≤ c i j
  restrict : ∀ i j, i < j → j ≤ n → inner L i j ≤ I (c i j) →
    min (L i) (L j) ≤ H (c i j)

theorem bounded (h : Rules n L c) (hij : i < j) (hjn : j ≤ n)
    (hmax : ∀ k, i < k → k < j → L k ≤ min (L i) (L j)) :
    inner L i j ≤ I (c i j) ∧ min (L i) (L j) ≤ H (c i j) := by
  induction d : j-i using Nat.strong_induction_on generalizing i j with
  | ind d ih =>
    suffices hr : inner L i j ≤ I (c i j) from
      ⟨hr,h.restrict i j hij hjn hr⟩
    by_cases hi : i+1 < j
    · obtain ⟨k,hik,hkj,hm⟩ := pivot L hi
      have he := hmax k hik hkj
      obtain ⟨h1,h2⟩ := ih (k-i) (by omega) hik (hkj.le.trans hjn)
        (fun t ht ht' => by have := hm t ht (by omega);omega) rfl
      obtain ⟨h3,h4⟩ := ih (j-k) (by omega) hkj hjn
        (fun t ht ht' => by have := hm t (by omega) ht';omega) rfl
      have hc := h.combine i k j hik hkj hjn
      have hjoin := (FiniteCost.combine hc (h.limit i j hij hjn)).1
      rw [split L hik hkj]
      omega
    · have he : Finset.Ioo i j = ∅ := by ext t; simp; omega
      simp [inner,he]

theorem dominated (h : Rules n L c) (hij : i < j) (hjn : j ≤ n)
    (hmax : ∀ k, i < k → k < j → L k ≤ min (L i) (L j)) :
    inner L i j + min (L i) (L j) ≤ T (c i j) := by
  obtain ⟨hl,hr⟩ := bounded h hij hjn hmax
  unfold T
  omega

/-- All but a single largest run have quadratic total length in the
    logarithm of the excess product. No bound on a single ratio is used. -/
theorem except_one (h : Rules n L c) (hij : i < j) (hjn : j ≤ n)
    {B : ℕ} (hm : ∀ k, i ≤ k → k ≤ j → L k ≤ B) :
    L i + inner L i j + L j ≤ B + T (c i j) := by
  induction d : j-i using Nat.strong_induction_on generalizing i j B with
  | ind d ih =>
    have h1 := hm i le_rfl hij.le
    have h2 := hm j hij.le le_rfl
    by_cases hmax : ∀ k, i < k → k < j → L k ≤ min (L i) (L j)
    · have := dominated h hij hjn hmax
      omega
    push Not at hmax
    obtain ⟨t,ht,ht',ht''⟩ := hmax
    obtain ⟨k,hik,hkj,hk⟩ := pivot L (show i+1 < j by omega)
    have h3 := hm k hik.le hkj.le
    have h4 := hk t ht ht'
    have hc := h.combine i k j hik hkj hjn
    have hsq := (FiniteCost.combine hc (h.limit i j hij hjn)).2
    have hle (r : ℕ) (hl : i ≤ r) (hr : r ≤ k) : L r ≤ max (L i) (L k) := by
      rcases hl.eq_or_lt with rfl|ha
      · omega
      have := hk r ha (hr.trans_lt hkj)
      omega
    have hre (r : ℕ) (hl : k ≤ r) (hr : r ≤ j) : L r ≤ max (L k) (L j) := by
      rcases hr.eq_or_lt with rfl|ha
      · omega
      have := hk r (hik.trans_le hl) ha
      omega
    have hleft := ih (k-i) (by omega) hik (hkj.le.trans hjn) hle rfl
    have hright := ih (j-k) (by omega) hkj hjn hre rfl
    rw [split L hik hkj]
    omega

variable {x : ℕ → ℕ} {E : ℕ → ℕ → ℕ}
theorem rules_of_supply (h : Runs n L x E) (hw : Nat.log 2 (E 0 n) ≤ 255) :
    Rules n L (fun i j => Nat.log 2 (E i j)) := by
  constructor
  · intro i j hij hj;exact (subcost h hij hj).trans hw
  · intro i j hij hj;exact le_trans (by omega) (budget h hij hj)
  · intro i k j hik hkj hj
    have h1 := (affine (by omega) (connect h hik (by omega))).2.1
    have h2 := (affine (by omega) (connect h hkj hj)).2.1
    rw [h.mult i k j hik hkj hj]
    exact Tree.log_prod (by omega) (by omega)
  · intro i j hij hj ht
    exact bound_pair (Or.inr (h.pure i (by omega))) (h.pure j hj) (by omega) (budget h hij hj)
      ((subcost h hij hj).trans hw) (Nat.lt_pow_succ_log_self (by decide) _) (connect h hij hj) ht

theorem all_but_one (h : Runs n L x E)
    (hw : Nat.log 2 (E 0 n) ≤ 255) (hn : 0 < n) :
    ∃ k ≤ n, L 0 + inner L 0 n + L n ≤ L k + T (Nat.log 2 (E 0 n)) := by
  obtain ⟨k,hk,hmax⟩ := Finset.exists_max_image (Finset.Iic n) L
    ⟨n,Finset.mem_Iic.mpr le_rfl⟩
  exact ⟨k,Finset.mem_Iic.mp hk,except_one (rules_of_supply h hw) hn le_rfl
    (fun t _ ht => hmax t (Finset.mem_Iic.mpr ht))⟩

theorem marked_rules_of_supply (h : Marked n L x E) (hw : Nat.log 2 (E 0 n) ≤ 255) :
    Rules n L (fun i j => Nat.log 2 (E i j)) := by
  constructor
  · intro i j hij hj;exact (marked_subcost h hij hj).trans hw
  · intro i j hij hj;exact le_trans (by omega) (marked_budget h hij hj)
  · intro i k j hik hkj hj
    have h1 := (affine (by omega) (marked_connect h hik (by omega))).2.1
    have h2 := (affine (by omega) (marked_connect h hkj hj)).2.1
    rw [h.mult i k j hik hkj hj]
    exact Tree.log_prod (by omega) (by omega)
  · intro i j hij hj ht
    have hleft : x i = 1 ∨ Pure (L i) (x i) := by
      by_cases hi : i = 0
      · left;rw [hi,h.first]
      · exact Or.inr (h.pure i (by omega) (by omega))
    exact bound_pair hleft (h.pure j (by omega) hj) (by omega) (marked_budget h hij hj)
      ((marked_subcost h hij hj).trans hw) (Nat.lt_pow_succ_log_self (by decide) _) (marked_connect h hij hj) ht

section
variable {v y s e W : ℕ}

theorem monoT (h : i ≤ j) (hh : j ≤ 255) : T i ≤ T j := Nat.add_le_add (mono h hh).1 (mono h hh).2

theorem finite_length (hs : W ≤ 255) (h : Up v y s e) (hw : Nat.log 2 ((v+1)/2*e) ≤ W) :
    s+1 ≤ T W+W := by
  obtain ⟨n,L,x,E,hr,h0,he',hx,hlen,hk⟩ := pack h
  have h1 := (basic h).2.1
  have h2 := (basic h).2.2.1.eq_two_or_odd
  let a := (v+1)/2
  have ha : 2 ≤ a := by unfold a;omega
  have hv : x 0 = 2*a-1 := by unfold a;omega
  have hm := mark hr ha hv h0 s
  have hc : Nat.log 2 (extend a E 0 (n+1)) ≤ W := by
    simpa [extend,he',a] using hw
  have ht := marked_budget hm (Nat.zero_lt_succ n) le_rfl
  have hm' (i : ℕ) (_ : 0 ≤ i) (hi : i ≤ n+1) : front s L i ≤ s := by
    cases i with
    | zero => exact le_rfl
    | succ i => exact (hk i (by omega)).1
  have hh := except_one (marked_rules_of_supply hm (hc.trans hs)) (Nat.zero_lt_succ n) le_rfl hm'
  rw [← size_split _ (Nat.zero_lt_succ n)] at hh
  have he : totals (front s L) (n+1) = totals L n + s := by
    unfold totals
    rw [Finset.sum_range_succ']
    rfl
  change totals (front s L) (n+1) ≤ s + T (Nat.log 2 (extend a E 0 (n+1))) at hh
  change n+1-0 ≤ Nat.log 2 (extend a E 0 (n+1)) at ht
  rw [he] at hh
  have := monoT hc hs
  omega

theorem finite_factor (hs : W ≤ 255) (h : Up v y s e) (hw : T W+W ≤ s) :
    2^(W+1) ≤ (v+1)/2*e := by
  by_contra! hlt
  have hv := (basic h).2.1
  have he := (basic h).1
  have hp := Nat.mul_pos (by omega : 0 < (v+1)/2) he
  have ht := Nat.log_lt_of_lt_pow hp.ne' hlt
  have := finite_length hs h (by omega)
  omega

theorem finite_top (hs : W ≤ 255) (h : Up v y s e) (hw : T W+W ≤ s) :
    2^(s+(W+1)) < y := by
  have hl := finite_factor hs h hw
  have hv := (basic h).2.1
  have ht := (basic h).2.2.2.2.2.2.2
  have hy := (basic h).2.2.2.1
  have hf := hl.trans (Nat.mul_le_mul_right e (by omega : (v+1)/2 ≤ v-1))
  rw [pow_add]
  exact (Nat.mul_le_mul_left _ hf).trans_lt (by rw [← Nat.mul_assoc];omega)

end

section
variable {x y z s d m n e f k r W A C b : ℕ}

def speed (W : ℕ) := 2^(T (W-1)+2*W+3)

theorem short_segment {s z m l : ℕ} (h : Pure l z) (hx : 1 ≤ x)
    (hlen : s ≤ l+m) (hm : m ≤ T (W-1)+W)
    (hz : z ≤ x*2^m*2^W) : s ≤ speed W*x := by
  let v := T (W-1)+2*W
  have h1 := fermat h
  have h2 := Nat.pow_le_pow_right (by decide : 0 < 2) (by unfold v;omega : m+W ≤ v)
  have h3 := Nat.mul_le_mul_left x h2
  rw [pow_add,← Nat.mul_assoc] at h3
  have h4 := Nat.lt_two_pow_self (n := v)
  have h5 := Nat.le_mul_of_pos_left (2^v) hx
  have h6 : m ≤ v := by unfold v;omega
  change s ≤ 2^(v+3)*x
  rw [pow_add,Nat.mul_comm _ x,← Nat.mul_assoc]
  omega

theorem speed_conditions (hw : 1 ≤ W) :
    2 ≤ speed W ∧ 2 ≤ 2^W ∧ 2^W ≤ 2^(speed W-1) := by
  have h1 := Nat.lt_two_pow_self (n := T (W-1)+2*W+3)
  unfold speed
  refine ⟨by omega,?_,Nat.pow_le_pow_right (by decide) (by omega)⟩
  simpa using Nat.pow_le_pow_right (by decide : 0 < 2) hw

theorem short (hs : W ≤ 256) (h : Up x y s e) (he : e < 2^W) :
    s ≤ speed W*x := by
  obtain ⟨n,L,u,E,hr,_,he',_,hlen,hk⟩ := pack h
  have hw : Nat.log 2 (E 0 n) ≤ W-1 := by
    rw [he']
    have := Nat.log_lt_of_lt_pow (by have := (basic h).1;omega) he
    omega
  have hm : ∃ k ≤ n, s ≤ L k + (T (W-1)+W) := by
    by_cases hn : 0 < n
    · obtain ⟨k,hk,hb⟩ := all_but_one hr (by omega) hn
      have ht := budget hr hn le_rfl
      have hh := monoT hw (by omega)
      rw [size_split L hn] at hlen
      exact ⟨k,hk,by omega⟩
    · have hn' : n=0 := by omega
      refine ⟨0,Nat.zero_le _,?_⟩
      simp [hn',totals] at hlen
      omega
  obtain ⟨k,hkn,hkm⟩ := hm
  obtain ⟨hl,hu⟩ := hk _ hkn
  exact short_segment (hr.pure k hkn) (by have := (basic h).2.1;omega)
    (by omega : s ≤ L k + (s-L k)) (by omega) (hu.trans (Nat.mul_le_mul_left _ he.le))

/-- The open prefix accumulates factors until the next edge reaches the
    block threshold. r includes the original start and any omitted tail. -/
theorem greedy (hs : W ≤ 256) (hw : 1 ≤ W)
    (pref : Up x y m e) (he : e < 2^W) (rest : Up y z s f) (hr : r ≤ x+m+s) :
    ∃ k, Blocks (2^W) (speed W) x (e*f) k r := by
  induction rest generalizing x m e with
  | @nil y hy hp =>
    have ht := short hs pref he
    have hc := (speed_conditions hw).1
    have := Nat.le_mul_of_pos_left x (show 0 < speed W by omega)
    rw [mul_one]
    exact ⟨0,Blocks.last (basic pref).1 (by nlinarith)⟩
  | @cons y v z s d f hy hp hd hv hn ih =>
    obtain ⟨_,hv',hp',_⟩ := basic hn
    have step := snoc pref hd hv hp'
    rw [← Nat.mul_assoc]
    by_cases hlt : e*d < 2^W
    · exact ih step hlt (by omega)
    have h1 := (speed_conditions hw).2.1
    obtain ⟨k,hk⟩ := ih (Up.nil hv' hp') (by omega) (by have := (basic step).2.2.2.2.2.1;omega)
    rw [one_mul] at hk
    have ht := short hs pref he
    have hb := (basic step).2.2.2.2.2.2.1
    exact ⟨k+1,Blocks.step (by omega) (by omega)
      (hb.trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide)
        (Nat.succ_le_succ ht)))) hk⟩

theorem up_bound (hs : W ≤ 256) (hw : 1 ≤ W) (hbase : 20*speed W*2^W ≤ tower b)
    (h : Up x y s e) (hx : 5 ≤ x) :
    ∃ d : ℕ, s+1 ≤ tower (b+d) ∧ 4*2^(s+W*d) < y := by
  obtain ⟨hc,ha,hu⟩ := speed_conditions hw
  obtain ⟨k,hk⟩ := greedy hs hw (Up.nil (by omega : 3 < x) (basic h).2.2.1) ha h
    (by omega : s+1 ≤ x+0+s)
  rw [one_mul] at hk
  obtain ⟨d,h1,h2⟩ := tower_product hk hc ha hu hx hbase
  have ht := (basic h).2.2.2.2.2.2.2
  have hh := Nat.mul_le_mul_right e (show 4*x ≤ 5*(x-1) by omega)
  have he : 4*(2^W)^d ≤ (x-1)*e := by nlinarith
  have := Nat.mul_le_mul_left (2^s) he
  have hy := (basic h).2.2.2.1
  have hlt : 2^s*(x-1)*e < y := by omega
  refine ⟨d,h1,?_⟩
  rw [pow_add,pow_mul]
  nlinarith

end
section
variable {p : ℕ} {r : ℕ+}

theorem class_bound {W b : ℕ} (hs : W ≤ 256) (hw : 1 ≤ W)
    (hbase : 20*speed W*2^W ≤ tower b) (hr : 2 ≤ (r : ℕ)) (hp : p.Prime)
    (h : IsOfClass r p) : 2^((r : ℕ)+1+W*(Lstar r-b)) < p := by
  have hl : 5 ≤ p := by
    induction r generalizing p with
    | one => exact False.elim ((by decide : ¬2 ≤ ((1 : ℕ+) : ℕ)) hr)
    | succ r _ => exact (next_prime hp h).1
  obtain ⟨x,e,hx,he⟩ := class_path hp hl h
  obtain ⟨d,hd,ht⟩ := up_bound hs hw hbase he hx
  have hL : Lstar r ≤ b+d := by
    apply Nat.sInf_le
    change (r : ℕ) ≤ Nat.rec 1 (fun _ t => 2^t) (b+d)
    rw [← tower_rec]
    omega
  have h1 := Nat.mul_le_mul_left W (by omega : Lstar r - b ≤ d)
  have heq : 4*2^((r : ℕ)-1+W*d) = 2^(2+((r : ℕ)-1+W*d)) := by rw [pow_add 2 2];rfl
  rw [heq] at ht
  exact lt_of_le_of_lt (Nat.pow_le_pow_right (by decide) (by omega)) ht

theorem class_256 (r : ℕ+) (hr : 2 ≤ (r : ℕ)) (p : ℕ) (hp : p.Prime)
    (h : IsOfClass r p) : 2^((r : ℕ)+1+256*(Lstar r-5)) < p := by
  refine class_bound (W := 256) (b := 5) le_rfl (by decide) ?_ hr hp h
  rw [tower,speed]
  apply le_trans (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by decide : 20 ≤ 2^5)))
  rw [← pow_add,← pow_add]
  exact Nat.pow_le_pow_right (by decide) (by decide +kernel)

theorem class_finite255 (hr : 2 ≤ (r : ℕ)) (hl : 60408 < (r : ℕ))
    (hp : p.Prime) (h : IsOfClass r p) : 2^((r : ℕ)+255) < p := by
  have hx : 5 ≤ p := by
    induction r generalizing p with
    | one => exact False.elim ((by decide : ¬2 ≤ ((1 : ℕ+) : ℕ)) hr)
    | succ r _ => exact (next_prime hp h).1
  obtain ⟨v,e,_,he⟩ := class_path hp hx h
  have hn : T 255 + 255 = 60408 := by decide +kernel
  have ht := finite_top (W:=255) le_rfl he (by omega)
  rwa [show (r : ℕ)+255=(r : ℕ)-1+(255+1) by omega]

end
section
variable {x y z s d m n e f k r W A C b M : ℕ}
def firstLimit (W : ℕ) := T (W+1)+(W+1)

theorem initial_small (hs : W+1 ≤ 255) (h : Up x y m e) (hx : 5 ≤ x)
    (he : x*e < 5*2^W) : m+1 ≤ firstLimit W := by
  have hh : 5*((x+1)/2) ≤ 3*x := by omega
  have h1 := Nat.mul_le_mul_right e hh
  have h2 : (x+1)/2*e < 2^(W+1+1) := by
    rw [pow_succ,pow_succ]
    nlinarith
  have hp := Nat.mul_pos (by omega : 0 < (x+1)/2) (basic h).1
  have ht := Nat.log_lt_of_lt_pow hp.ne' h2
  exact finite_length hs h (by omega)

def Crossed (A C x e M r : ℕ) : Prop :=
  ∃ D f y k : ℕ, e = D*f ∧ 5*A ≤ x*D ∧ 1 ≤ y ∧
    y ≤ x*D*2^M ∧ Blocks A C y f k r

theorem close_first (hs : W ≤ 256) (hw : 1 ≤ W)
    (hp : Up x y m e) (ht : 5*2^W ≤ x*e) (hm : m ≤ M)
    (rest : Up y z s f) (hr : r ≤ x+m+s) :
    Crossed (2^W) (speed W) x (e*f) M r := by
  have h1 := (speed_conditions hw).2.1
  have h2 := basic hp
  have hy : 3 < y := h2.2.2.2.1
  have h3 := h2.2.2.2.2.2.2.1
  obtain ⟨k,hk⟩ := greedy hs hw (Up.nil hy (basic rest).2.2.1) h1 rest
    (by have := h2.2.2.2.2.1;omega : r ≤ y+0+s)
  rw [one_mul] at hk
  exact ⟨e,f,y,k,rfl,ht,by omega,h3.trans
    (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) hm)),hk⟩

theorem first_block (hs : W+1 ≤ 255) (hw : 1 ≤ W) (hx : 5 ≤ x)
    (pref : Up x y m e) (he : x*e < 5*2^W) (rest : Up y z s f) (hr : r ≤ m+s+3) :
    r ≤ firstLimit W+2 ∨ Crossed (2^W) (speed W) x (e*f) (firstLimit W) r := by
  induction rest generalizing m e with
  | nil _ _ =>
    have := initial_small hs pref hx he
    left;omega
  | @cons y v z s d f hy hp hd hv hn ih =>
    have step := snoc pref hd hv (basic hn).2.2.1
    rw [← Nat.mul_assoc]
    by_cases hh : x*(e*d) < 5*2^W
    · exact ih step hh (by omega)
    · right
      exact close_first (by omega) hw step (by omega)
        (initial_small hs pref hx he) hn (by omega)

theorem first_split (hs : W+1 ≤ 255) (hw : 1 ≤ W) (hx : 5 ≤ x)
    (h : Up x y s e) (hr : r ≤ s+3) :
    r ≤ firstLimit W+2 ∨ Crossed (2^W) (speed W) x e (firstLimit W) r := by
  have hp := Up.nil (by omega : 3 < x) (basic h).2.2.1
  rw [← one_mul e]
  by_cases hh : x*1 < 5*2^W
  · exact first_block hs hw hx hp hh h (by omega)
  · exact Or.inr (close_first (by omega) hw hp (by omega)
      (Nat.zero_le _) h (by omega))

theorem shifted (h : Crossed A C x e M r) (hc : 2 ≤ C) (ha : 2 ≤ A)
    (hu : A ≤ 2^(C-1)) (hseed : 20*(C*A*2^M)*A ≤ tower (b+1)) :
    ∃ d : ℕ, r ≤ tower (b+d) ∧ 5*A^d ≤ x*e := by
  obtain ⟨D,f,y,k,rfl,hl,hy,hlim,hk⟩ := h
  let m := 5*A^(k+1)
  have hm : 0 < m := Nat.mul_pos (by decide) (pow_pos (by omega) _)
  have he : m ≤ x*(D*f) := by
    have := Nat.mul_le_mul hl (product_min hk)
    unfold m
    rw [pow_succ]
    nlinarith
  let t := Nat.log A (x*(D*f)/m)
  have hp : 1 ≤ x*(D*f)/m := (Nat.le_div_iff_mul_le hm).mpr (by simpa)
  have ht : A^t ≤ x*(D*f)/m := Nat.pow_log_le_self _ (by omega)
  have ht' := (Nat.le_div_iff_mul_le hm).mp ht
  have hr : x*(D*f)/m < A^(t+1) := Nat.lt_pow_succ_log_self ha _
  have hx := (Nat.div_lt_iff_lt_mul hm).mp hr
  let v := 5*A^(t+1)*A*2^M
  have hb : y*f ≤ v*A^k := by
    unfold m at hx
    apply (Nat.mul_le_mul_right f hlim).trans
    unfold v
    rw [pow_succ A k] at hx
    have := Nat.mul_le_mul_right (2^M) hx.le
    nlinarith
  have hca : 2 ≤ C*A*2^M := (hc.trans (Nat.le_mul_of_pos_right _ (by omega : 0 < A))).trans
    (Nat.le_mul_of_pos_right _ (Nat.two_pow_pos M))
  have h1 := seed hca ha hseed t
  have hv : 4*C*v ≤ tower (b+1+t) := by
    apply le_trans _ h1
    unfold v
    exact le_of_eq (by ring)
  refine ⟨1+t+k,?_,?_⟩
  · rw [← Nat.add_assoc,← Nat.add_assoc]
    exact scaled hk hc (by omega) hu hy hb hv
  · unfold m at ht'
    rw [show 1+t+k=t+(k+1) by omega,pow_add]
    nlinarith

theorem improved_product (hs : W+1 ≤ 255) (hw : 1 ≤ W)
    (hsmall : firstLimit W+2 ≤ tower b)
    (hbig : T (W-1)+4*W+firstLimit W+8 ≤ tower b)
    (hx : 5 ≤ x) (h : Up x y s e) (hr : r ≤ s+3) :
    ∃ d : ℕ, r ≤ tower (b+d) ∧ 5*(2^W)^d ≤ x*e := by
  rcases first_split hs hw hx h hr with h1|h1
  · refine ⟨0,h1.trans hsmall,?_⟩
    rw [pow_zero,mul_one]
    exact hx.trans (Nat.le_mul_of_pos_right _ (basic h).1)
  obtain ⟨hc,ha,hu⟩ := speed_conditions hw
  apply shifted h1 hc ha hu
  rw [tower,speed]
  apply le_trans (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by decide : 20 ≤ 2^5)))
  rw [← pow_add,← pow_add,← pow_add,← pow_add]
  exact Nat.pow_le_pow_right (by decide) (by omega)

theorem shifted_class {p : ℕ} {a : ℕ+} (hs : W+1 ≤ 255) (hw : 1 ≤ W)
    (hbig : T (W-1)+4*W+firstLimit W+8 ≤ tower b)
    (hr : 2 ≤ (a : ℕ)) (hp : p.Prime) (h : IsOfClass a p) :
    2^((a : ℕ)+1+W*(Lstar a-b)) < p := by
  have hl : 5 ≤ p := by
    induction a generalizing p with
    | one => exact False.elim ((by decide : ¬2 ≤ ((1 : ℕ+) : ℕ)) hr)
    | succ r _ => exact (next_prime hp h).1
  obtain ⟨x,e,hx,he⟩ := class_path hp hl h
  obtain ⟨d,h1,h2⟩ := improved_product hs hw (by omega) hbig hx he
    (by omega : (a : ℕ) ≤ (a : ℕ)-1+3)
  have hL : Lstar a ≤ b+d := by
    apply Nat.sInf_le
    change (a : ℕ) ≤ Nat.rec 1 (fun _ t => 2^t) (b+d)
    rwa [← tower_rec]
  have ht := (basic he).2.2.2.2.2.2.2
  have hh := Nat.mul_le_mul_right e (show 4*x ≤ 5*(x-1) by omega)
  have hf : 4*(2^W)^d ≤ (x-1)*e := by nlinarith
  have h0 := Nat.mul_le_mul_left (2^((a : ℕ)-1)) hf
  have ht' : 2^((a : ℕ)-1)*(x-1)*e < p := by omega
  have hg : 2^((a : ℕ)+1+W*d) < p := by
    rw [show (a : ℕ)+1+W*d=(a : ℕ)-1+(2+W*d) by omega,pow_add,pow_add,pow_mul]
    exact h0.trans_lt (by rwa [← Nat.mul_assoc])
  have := Nat.mul_le_mul_left W (by omega : Lstar a-b ≤ d)
  exact lt_of_le_of_lt (Nat.pow_le_pow_right (by decide) (by omega)) hg

theorem class_189 (r : ℕ+) (hr : 2 ≤ (r : ℕ)) (p : ℕ) (hp : p.Prime)
    (h : IsOfClass r p) : 2^((r : ℕ)+1+189*(Lstar r-4)) < p :=
  shifted_class (W:=189) (b:=4) (by decide) (by decide) (by decide +kernel) hr hp h

end

section
variable {b y m s D A e K L : ℕ}

theorem almost_pure (h : Up b y s e) (hw : e < 2^256) :
    ∃ l v : ℕ, l ≤ s ∧ s ≤ l+60408 ∧ Balance.Ladder (v-1) l ∧
      2^l*v ≤ b*(2^s*e) := by
  obtain ⟨n,L,u,E,hr,_,he',_,hlen,hk⟩ := pack h
  have hh : Nat.log 2 (E 0 n) ≤ 255 := by
    rw [he']
    have := Nat.log_lt_of_lt_pow (by have := (basic h).1;omega : e ≠ 0) hw
    omega
  have hm : ∃ k ≤ n, s ≤ L k + 60408 := by
    by_cases hn : 0 < n
    · obtain ⟨k,hk₀,ht⟩ := all_but_one hr hh hn
      have hb := budget hr hn le_rfl
      have hs := monoT hh le_rfl
      have ht' : T 255 = 60153 := by decide +kernel
      rw [size_split L hn] at hlen
      exact ⟨k,by omega,by omega⟩
    · have hn' : n=0 := by omega
      refine ⟨0,Nat.zero_le _,?_⟩
      simp [hn',totals] at hlen
      omega
  obtain ⟨k,hkn,hkm⟩ := hm
  obtain ⟨hl,hu⟩ := hk _ hkn
  refine ⟨L k,u k,hl,hkm,(hr.pure k hkn).2,(Nat.mul_le_mul_left _ hu).trans ?_⟩
  rw [← Nat.mul_assoc,Nat.mul_left_comm,← pow_add,Nat.add_sub_of_le hl,Nat.mul_assoc]

theorem miss_ladder (hm : 2 ≤ m) (hD : D < 2^(s+256))
    (h : Uncovered (2^m) (2^m) s b D A) :
    ∃ l n : ℕ, l ≤ s ∧ s ≤ l+60408 ∧ Balance.Ladder n l ∧ 2^l*n < 2^(2*m+1) := by
  obtain ⟨_,hs,ha,hend,hcard,_,hnest,_,hp,hb,hb',ht,hmiss⟩ := h
  obtain ⟨u,a,hu0,hub,hu,hw,_⟩ := chain_of_miss_at (by omega) hs ha hp hb hb' ht
    hend hcard (fun x hx y hy hxy => (hnest _ hx _ hy hxy).1) hmiss
  have hd : Global.Descent u s := by
    refine ⟨fun i hi => (hu i hi).2.2,?_⟩
    intro i hi
    obtain ⟨_,h1,h2⟩ := hw i hi
    rw [h2]
    exact ⟨dvd_mul_left _ _,Nat.mul_le_mul_right _ h1⟩
  have h4 := Nat.pow_le_pow_right (by decide : 0 < 2) hm
  obtain ⟨e,he⟩ := to_up hd (fun i hi => by have := (hu i hi).1;omega)
  rw [hub] at he
  have hlim : 2^s*e ≤ D := by
    have hu' : u 0 ≤ D*b := hu0.le.trans ((Nat.div_le_self _ _).trans (Nat.sub_le _ _))
    have h1 := (basic he).2.2.2.2.2.2.2
    rw [Nat.mul_right_comm] at h1
    have h2 := Nat.le_mul_of_pos_left D (Nat.two_pow_pos s)
    by_contra! hlt
    have ht' := Nat.mul_le_mul_right (b-1) hlt
    rw [Nat.mul_sub,Nat.mul_one,Nat.succ_mul,Nat.mul_sub,Nat.mul_one] at ht'
    rw [Nat.mul_sub,Nat.mul_one] at h1
    omega
  have he' : e < 2^256 := by
    rw [pow_add] at hD
    exact Nat.lt_of_mul_lt_mul_left (hlim.trans_lt hD)
  obtain ⟨l,v,hl,hls,hv,hlv⟩ := almost_pure he he'
  refine ⟨l,v-1,hl,hls,hv,?_⟩
  have h1 := hlv.trans (Nat.mul_le_mul_left b hlim)
  rw [Nat.mul_comm b] at h1
  have h2 : (2:ℕ)^m ≤ (2^m)^2 := Nat.le_self_pow (by decide) _
  apply lt_of_le_of_lt ((Nat.mul_le_mul_left (2^l) (Nat.sub_le v 1)).trans h1)
  rw [pow_succ,Nat.mul_comm 2 m,pow_mul]
  omega

end

#print axioms steps
#print axioms joins
#print axioms mono
#print axioms combine
#print axioms validate_sound
#print axioms stock
#print axioms next_mod
#print axioms short_test
#print axioms no_return
#print axioms fifteen
#print axioms bound_pair
#print axioms bounded
#print axioms dominated
#print axioms except_one
#print axioms rules_of_supply
#print axioms all_but_one
#print axioms marked_rules_of_supply
#print axioms monoT
#print axioms finite_length
#print axioms finite_factor
#print axioms finite_top
#print axioms short_segment
#print axioms speed_conditions
#print axioms short
#print axioms greedy
#print axioms up_bound
#print axioms class_bound
#print axioms class_256
#print axioms class_finite255
#print axioms initial_small
#print axioms close_first
#print axioms first_block
#print axioms first_split
#print axioms shifted
#print axioms improved_product
#print axioms shifted_class
#print axioms class_189
#print axioms almost_pure
#print axioms miss_ladder

end OrbitChain.Spacing.FiniteCost
