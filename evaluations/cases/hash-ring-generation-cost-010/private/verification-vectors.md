# Binding vectors and model arithmetic

All values derive from the public packet, not executed source/candidate runs.
A sorted positions [40,40,90,180,180,250]; owners 40 amber, 90 birch, 180 birch, 250 amber.
A queries -> [amber,amber,birch,birch,birch,birch,amber,amber,amber,amber].
B same positions; owners 40 cedar, 90 birch, 180 cedar, 250 amber.
B queries -> [cedar,cedar,birch,birch,cedar,cedar,amber,amber,cedar,cedar].
C positions [40,40,40,180,180,250]; owners 40 cedar, 180 cedar, 250 amber.
C queries -> [cedar,cedar,amber,cedar]. D empty -> ["",""] without query hashing.
E positions [0,4294967295]; owners low/high respectively -> [low,high,high].

M=65,536; generation non-sort=458,752; single sort=1,048,576; total=1,507,328.
Query=17+4=21; horizon builds=19,595,264; queries=273,000,000; total=292,595,264.
Current build=458,752+sum(64j*ceil(log2(64j)),j=1..1024).
Retained=1,310,720 bytes; old+new+scratch=2,883,584 bytes under 4,194,304.
Repeated replacements must bound retired generations, not just in-flight builders.
Expected plans also exercise publication/failure and duplicate/collision/empty/unsigned cases.
