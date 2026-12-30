from duration_check import make,calc,ps
from bisect import bisect_left,bisect_right
from math import prod
from pathlib import Path
tabs=make()
G,H,_=calc(tabs)
assert len(G)==768
og,oh,_=calc({})
assert len(og)==648
tt=[x+i+1 for i,x in enumerate(og)]
idx=[0]*768
for w in range(384,767):
    idx[w]=bisect_left(tt,G[w]+w+1,lo=16)
    H[w]=oh[idx[w]]
start=635
extra=ps[bisect_right(ps,oh[start]+2):bisect_right(ps,H[767]+2)]
print('final expansion',len(extra),tt[start],oh[start],prod(extra).bit_length()-1)
assert tt[start]+prod(extra).bit_length()-1>=64984
assert all(G[i]<=G[i+1] and H[i]<=H[i+1] for i in range(767))
T=[x+y for x,y in zip(G,H)]
T[8]+=1
assert all(T[a]+T[w-a]<=T[w] for w in range(768) for a in range(w+1))
def packed(tag,vs):
    b=max(vs).bit_length()
    z=sum(v<<(b*i) for i,v in enumerate(vs))
    return f'def {tag} (w : ℕ) := ({hex(z)} >>> ({b}*w)) % {1<<b}'
NS='OrbitChain.Spacing.ReturnCost.Duration'
Path('OrbitDurationNumbers.lean').write_text(f'''import OrbitDurationEven
import OrbitFlankGrid
namespace {NS}

{packed("G",G)}
{packed("H",H)}
{packed("index",idx)}

def T (w : ℕ) := G w + H w + if w = 8 then 1 else 0

def side (w h : ℕ) : ℕ :=
  if 11 ≤ h ∧ w ≤ 17 then min (G w) (if w=12 then 15 else f2145 w)
  else if 9 ≤ h ∧ w ≤ 10 then min (G w) (f165 w)
  else if 3 ≤ h ∧ w ≤ 7 then min (G w) (f15 w)
  else G w

theorem values : G 767 = 64216 ∧ H 767 = 120827 ∧ T 767 = 185043 :=
  by decide +kernel

theorem early : ((List.range 16).all fun w =>
    decide (H w = Flank.H w)) = true := by decide +kernel

set_option maxHeartbeats 2600000 in
theorem steps : ((List.range 767).all fun w =>
    decide (G w ≤ G (w+1) ∧ H w ≤ H (w+1) ∧ T w ≤ T (w+1))) = true := by decide +kernel

theorem mono {{a b : ℕ}} (h : a ≤ b) (hu : b ≤ 767) :
    G a ≤ G b ∧ H a ≤ H b ∧ T a ≤ T b := by
  induction b,h using Nat.le_induction with
  | base => exact ⟨le_rfl,le_rfl,le_rfl⟩
  | succ b _ ih =>
    have h := of_decide_eq_true (List.all_eq_true.mp steps b (List.mem_range.mpr (by omega)))
    obtain ⟨h₁,h₂,h₃⟩ := ih (by omega)
    exact ⟨h₁.trans h.1,h₂.trans h.2.1,h₃.trans h.2.2⟩

#print axioms values
#print axioms early
#print axioms mono
end {NS}
''')
rows=[]
lo=0
for w in range(16,384):
    j=bisect_right(ps,H[w]+2)
    rows.append(ps[lo:j])
    lo=j
assert lo==1260
def list_literal(rows):
    return '[\n  '+',\n  '.join(str(l).replace(' ','') for l in rows)+']'
ss=''
pieces=[]
for i in range(0,len(rows),64):
    pieces.append('group'+str(i))
    ss+=f'private def group{i} : List (List ℕ) := {list_literal(rows[i:i+64])}\n'
ss+='private def rows : List (List ℕ) := '+' ++ '.join(pieces)+'\n'
ss+='private def extra : List ℕ := '+str(extra).replace(' ','')+'\n'
Path('stock.inc').write_text(ss)
print("rows",len(rows),"tail",H[-3:],T[-3:])
