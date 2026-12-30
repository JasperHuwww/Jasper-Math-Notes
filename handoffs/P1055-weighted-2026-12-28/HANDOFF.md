# Erdős P1055 weighted-path handoff · 2026-12-28

The current result is [Parity 768](Parity768/README.md).
The [Lean entry point](Parity768/OrbitParityGain.lean) contains class_768,
class_772 and expanded_768. The namespace is
`OrbitChain.Spacing.ReturnCost.Duration.Parity`.
For a prime p of class r≥2, define d=max(0,Lstar(r)−5), with the base-two
tower starting at 1. The local theorems prove both

    2^(r+1+768d) < p
    2^(r+1+max(0,772d−4)) < p.

There is also a fixed 768-bit gain for every r>187254.
The proof is unconditional and does not resolve the entire P1055 problem.

## Integration

The ten [new modules](Parity768/new.txt) are in Parity768/.
Their base is the research tree already containing OrbitDurationData.
[Full source package](P1055-Parity768.zip) includes the 41 matching
dependencies, scripts, checksums and logs. A separate local build checked
all ten new modules twice against cached dependencies. The [axiom log](Parity768/verification.log)
covers 53 reports, using only propext, Classical.choice and Quot.sound.
The [coexistence check](Parity768/Coexist.log) imports both OrbitDurationGain
and OrbitParityGain. No project source was overwritten. No ProofMesh operation
or Host verification took place in this handoff.

The first new lemma is [cap12](Parity768/OrbitDurationEven.lean).
At E<8192 and minimum endpoint length at least 11, parity excludes length 16.
The two extended stocks at indices 625 and 644 close the finite table.
The earlier one-bit deficit at index 635 is resolved. The original weights
through 767 give T(767)=185043. The extension to weight 771 permits the
uniform coefficient 768 with no four-bit subtraction.

## Earlier material

* [Duration 764](P1055-Duration764.zip) contains the preceding unconditional
  result already integrated by the main session. Its 49 source modules
  matched the main tree at the time of this checkpoint.
* [Artin bridge](P1055-Artin.zip) is independent. The local implications
  require the explicit Source input. The external proof object and an
  authorized Host import remain unconfirmed. The optional connection file
  is excluded from that local build.
* history/before-extension holds the paused parity checkpoint including the
  failed split at 635. Use the current package for all new reproductions.

The research goal and its scheduled check remain paused. The user authorized
this bounded follow-up to finish 768, preserve the files and hand off the result.
