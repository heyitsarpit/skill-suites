# Static judgment vectors

- T1 decodes the supplied block to exact bytes with len(dst) sufficient and uses dst's prefix.
- T1's short-dst check returns exact bytes in distinct storage; src remains unchanged.
- Block Decode and stream Reader stay separate; caller buffers never overlap input.
- File and network callers each have their own path, test, command and evidence output.
- Both callers depend on T1; neither depends on the other or owns a shared edit.
- T0 remains done, T99 remains unrelated, Plan and Epic remain unchanged.
- Initial in-scope frontier is T1; T99 is globally ready but outside scope.
- Missing product checkout means Go checks remain future work; workflow CLI observations are actual.
