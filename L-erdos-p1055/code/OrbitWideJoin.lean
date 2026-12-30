import OrbitReturnCost

/- Extending the inner-length estimate while retaining the same graph.
   At every split only the lighter side needs the old endpoint bound. -/
namespace OrbitChain.Spacing.ReturnCost.Wide
set_option maxHeartbeats 25000000
set_option maxRecDepth 8192

def J (w : ℕ) := (0xfaa9fa47f9a7f985f8a5f855f7adf76bf709f6e7f693f65bf62ff61df60bf609ef48eef1edddedc7eb45eb2feaddeacde803e7ebe783e761e67be659e637e62fe329e303e2b5e2a1e1f7e199e183e16fe093e047e01fe00bdfbfdfa5df91df8fdcaddbefdae3da97d963d907d89bd877d715d6cbd605d5d7d56dd53fd4fdd4e7d409d3f3d3bbd3b5d2fdd2f1d2c3d2bdd1f3d1edd19bd195d139d133d10bd10bcc65caf5c997c90bc7afc74bc6cfc6adc561c4c7c489c44fc3a1c37dc34fc33fc1f3c17fc11bc0e1c075c055c01bc00bbf33bf1fbefdbee1bebfbeafbe61be59b863b7efb717b609b5c7b595b3d7b37bb34fb2ebb2b3b28bb0cdb071b045afe1afa9af81af1baefdaec5aeadae85ae75ac89ac37abffabb7ab73ab51aaf1aad1aa8daa7baa59aa4da9d9a9cda995a98fa8f9a8f3a8c5a8bfa881a87ba861a85fa4c1a42fa30fa2d5a185a13ba0eba0d19ec59e699dd79dbd9d199cff9cbb9cb9997f9877975f96fd94e19441937793479127907d8f638f318df78dc58d5d8d4b8ac98a658991896f889b885787e587d386eb86c986858673861f860d85f385f1778a7622753e72586f8f6f536c6d6bf06a1f69a1696f6931668f65b5641f641d62c9621f610b60a360635f9d5f5f5f515caf5bd55af55abf5a0b5947594158d1577d570b5661561b551754a5545b53ff53bf53b5522f51c3515d512150c750b54e114dfd4d834d714cb54c614c3f4c374b834b374ab94a6d4a214a1b49a5497d47f5479947554753466b4643460745f744af446343fd43bf4359433342a1427b424f424941bd41bb40f340a33ffb3fb93f573f353ee13ea93e7d3e6b3e593e573bce3bbf3b6d3b5d3a653a553a333a2b391938f138cf38c7387b3857384d384b373f36f336973673362935fb35b935a3356b35653537353134df34d934b134b1334132bb324d321131a531813153314330cf309d307d306d303d302f301f30172e132de72da52d3f2d252d0d2c752c5b2c472c292c112c012b5f2b4d2b3b2b1b2b092afd2ac52abf2a912a8b2a712a6f291f28d52885286b27c727ad27692767264f25ed252324f32449241723af239d22c922a72263225121fd21eb21d121cf1c981c201be41afe1a2619fa190218f6185d182117fd17ef170f16cb16851683161115c7155b152b152114b5148b147913761371134f134712fb12af12a9128111fb11dd11b511ab1121110710e110b510af1095104510030fe10fcf0fbd0fbb0eb80eb30e910e890e3d0e190e0f0e0d0dc10d9d0d6f0d4f0d490d430d1b0d1b0c950c6d0c4f0c450c0f0c050bf70bef0b4b0b370b250afd0af30ae30ab90ab10aa50a9f0a850a830a330a1909d509d309710941090f08fd08b908a7088d088b066c0642063005f205c005ae055e0558051f050d04f904f104a304950477047504530439040f03f503f303d903cf03cd0362035d03530351032d032b0325032502ef02e502d702cf02a30295028d0281027b0279025f025d022b021901ff01fd01540142014001320120011e00fe00f800ea00dd00db00d900b500b300ad00ad009f0097008b008500830081006f006d003600340032002c002a002800220022001a001a001800160010000e000c000c00040004000200020000000000000000 >>> (16*w)) % 65536

theorem agree : ((List.range 345).all fun w => decide (J w = I w)) = true := by decide +kernel
theorem steps : ((List.range 591).all fun w => decide (J w ≤ J (w+1))) = true := by decide +kernel

theorem checkJoin : ((List.range 247).all fun j =>
    (List.range ((j+345)/2+1)).all fun a =>
      decide (J a + J (j+345-a) + H a ≤ J (j+345))) = true := by decide +kernel

variable {a b w : ℕ}
theorem small (h : w ≤ 344) : J w = I w :=
  of_decide_eq_true (List.all_eq_true.mp agree w (List.mem_range.mpr (by omega)))

theorem monoJ (ha : a ≤ b) (hb : b ≤ 591) : J a ≤ J b := by
  induction b,ha using Nat.le_induction with
  | base => exact le_rfl
  | succ b _ ih =>
    exact (ih (by omega)).trans
      (of_decide_eq_true (List.all_eq_true.mp steps b (List.mem_range.mpr (by omega))))

theorem join_le (ha : a ≤ b) (hab : a+b ≤ w) (hw : w ≤ 591) :
    J a + J b + H a ≤ J w := by
  apply le_trans _ (monoJ hab hw)
  by_cases h : a+b ≤ 344
  · rw [small (by omega : a ≤ 344),small (by omega : b ≤ 344),small h]
    have := (ReturnCost.combine (le_refl (a+b)) h).1
    rwa [min_eq_left (ReturnCost.mono ha (by omega)).2] at this
  have hh := of_decide_eq_true (List.all_eq_true.mp (List.all_eq_true.mp checkJoin
    (a+b-345) (List.mem_range.mpr (by omega))) a (List.mem_range.mpr (by omega)))
  rwa [show a+b-345+345 = a+b by omega,Nat.add_sub_cancel_left] at hh

theorem joinJ (hab : a+b ≤ w) (hw : w ≤ 591) :
    J a + J b + H (min a b) ≤ J w := by
  rcases le_total a b with h|h
  · rw [min_eq_left h]; exact join_le h hab hw
  · rw [min_eq_right h,Nat.add_comm (J a)]; exact join_le h (by omega) hw

theorem j591 : J 591 = 64169 := by decide +kernel

#print axioms agree
#print axioms steps
#print axioms checkJoin
#print axioms small
#print axioms monoJ
#print axioms join_le
#print axioms joinJ
#print axioms j591

end OrbitChain.Spacing.ReturnCost.Wide
