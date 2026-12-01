# CHORUS Slime Runtime

This repository supplies the patched Slime backend for
[CHORUS](https://github.com/silicon-evol/CHORUS). Clone the CHORUS root with its
pinned submodules; this integration snapshot is not a standalone CHORUS checkout.

CHORUS rollout, reward gate, worker and objective implementations live in the
root package. Compatibility imports here forward to that package. Distributed
tensor/schema and SGLang hooks remain in this runtime.

Use the [CHORUS documentation](https://github.com/silicon-evol/CHORUS#choose-a-workflow)
for installation and experiments. Do not use upstream quick-start commands
against this snapshot or update this dependency independently.

## Attribution

Slime is an upstream LLM post-training framework:
[THUDM/slime](https://github.com/THUDM/slime).
See its [documentation](https://thudm.github.io/slime/) for upstream features.
Original Apache-2.0 license text and notices are retained in this repository.
