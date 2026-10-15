# Provenance and bounded adaptation
S2 source: https://github.com/golang/snappy, decode.go at
9ae09f520e93143c782aa6088d18a5e300c69dd0; current checkout HEAD statically verified.
Source SHA256 d18764a5aff355a9ee3bbe7619b04b9e81a2578a94de0d2347dcc59bea6813e6.
BSD-3-Clause LICENSE retained verbatim, with source copyright notice retained separately.
LICENSE SHA256 f69f157b0be75da373605dbc8bbf142e8924ee82d8f44f11bcaf351335bf98cf.
Source facts: Reader uses readFull; incomplete EOF becomes ErrCorrupt except clean header EOF;
error and decoded indices are sticky until Reset clears error, indices and readHeader.
Complete-target source error precedence follows the io.ReadFull contract, not an executed run.
Public I12 import staging, adapter, fixture constructors and scenario inventory are independently
authored fictional adaptations. They are not upstream tests or observed reproduction claims.
No source, candidate, fixture, harness or workload execution or benchmark occurred.
Set slot 041 isolates real production boundary/error outcomes; 038 proxy, 039 reuse, 040 trace,
042 human ambiguity are separate mechanisms. Finite coverage cannot certify arbitrary framing.
Private answers/rubric are withheld; public facts entail every binding without exposing scoring.
