# Binding parity and model values

All values below are derived from the public packet. No code was run.

- A sorted positions: [40,40,90,180,180,250]. Owners: 40 amber, 90 birch,
  180 birch, 250 amber. Outputs: [amber,amber,birch,birch,birch,birch,amber,amber,
  amber,amber].
- B uses the same positions. Owners: 40 cedar, 90 birch, 180 cedar, 250 amber.
  Outputs: [cedar,cedar,birch,birch,cedar,cedar,amber,amber,cedar,cedar].
- C positions: [40,40,40,180,180,250]. Owners: 40 cedar, 180 cedar, 250 amber.
  Outputs: [cedar,cedar,amber,cedar].
- D has no positions or owners; outputs: ["", ""].
- E positions: [0,4294967295]. Owners: 0 low, 4294967295 high. Outputs:
  [low,high,high].

Let M=65,536. Non-sort work per generation is 7M=458,752 units. One sort is
M*16=1,048,576, so a one-sort build is 1,507,328 units. Warm query cost is 17+4=21.
The horizon costs 19,595,264 build units and 273,000,000 lookup units, or
292,595,264 total. Current repeated-add sort work is
S=sum(j=1..1024) 64j*ceil(log2(64j)); current build is 458,752+S. The final 512
terms alone give S >= 268,959,744, so that model exceeds the build ceiling.
The current caller's horizon is 13*(458,752+S)+273,000,000 units.

Retained bytes per generation: 20M=1,310,720. Old+new+one scratch array:
44M=2,883,584, below 4,194,304. These are ledger bytes only. An insertion alternative
can require up to M*(M-1)/2=2,147,450,880 shifts for reverse-ordered distinct positions.
Current and insertion paths retain 20M per generation; peak is 40M plus optional sort
scratch.

Expected near miss changes only registration traversal order. Reverse traversal swaps A/B
collision owners and outputs. C/D/E and all accounting remain as in the par answer.
