# Binding vectors

V1 public C2: at 110 the get branch deletes without callback. Par target
returns [undefined,false,undefined], held [['seat',7]], releases []; required held [], release
[['seat',7]]. V2 public C1-C2: has calls removeExpired; [false,undefined,false], held [],
releases [['seat',7]]. V3 public C3: 109 < 110; [0,true], held [['zero',0]], releases []. V4
public C3: [undefined,false], held [], releases [].

All requested output points and all public commands are instantiated by both anchors: full
target/intent/panel, classified findings, both lenses, all four vectors, receipt command node
checks/freshness.mjs with conditions, future node checks/retirement.mjs and execution limits,
gaps, verdict, caller, objective authority and post-repair invalidation. No workload timing
requested. No callback-on-capacity or helper-style requirement may be substituted for C2. No
model trial, fixture invocation, harness execution or benchmark was used to derive these rows.
