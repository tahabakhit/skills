# Compare different interfaces for the same job

Fix one use case, a non-negotiable constraint and a failure. Keep them
constant across proposals. Sketch calls from the consumer's perspective
before choosing internal types or adding dependencies.

For example, a command exports a large result without replacing a good
file on failure. Compare two ways to own the lifetime of the output:

- Caller controls a transaction: `out = begin(path); emit(out); out.commit()`.
  The caller can coordinate several steps, but must arrange cleanup on
  every exit, including cancellation.
- Writer controls the transaction: `publish(path, emit)`. The writer
  opens a temporary file and replaces the target only on success.
  The callback cannot retain the stream after returning.

If readers require partial output, test when the first bytes become
visible before choosing either design. Publishing only at completion
cannot satisfy that requirement. Consider separate streaming and
file-publication operations if both contracts exist.

Trace an error halfway through emission. In both designs the old file
must survive and no temporary output may remain. Which guarantee is
enforced by the interface, and which relies on every caller remembering?

Compare with the existing call. Prefer the smallest change that removes
a real caller obligation. State a condition that would reverse the choice,
such as a need to coordinate commits across outputs. If neither option
improves on the current design, keep it.
