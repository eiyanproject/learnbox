# lib/

Python and support code that lessons use at run time.

| Folder | Purpose |
|---|---|
| `awslab/` | Runs the real AWS CLI against a local AWS emulator, with per-lesson starting state |
| `netlab/` | Simulated networks for the CCNA track (topologies, Cisco IOS-style commands, protocols) |
| `octave/` | MATLAB functions GNU Octave lacks (`datetime`, `categorical`, …), so the MATLAB track runs on Octave |
| `csharp/`, `ctest/` | Test harnesses for the C# and C tracks |
| `prose/` | Checks that code examples in lessons actually run |
| `tests/` | Tests for the labs above |
