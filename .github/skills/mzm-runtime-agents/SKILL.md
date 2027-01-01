---
name: mzm-runtime-agents
description: Use when maintaining the MZM Agent Runtime stub catalog (151–180) or its numbering, namespace, scaffold-metadata, and conformity checks in this repository.
---

# MZM Runtime Agents catalog work

Treat this repository as a **catalog and static conformity consumer** for C# stubs 151–180. The documented checks concern inventory and consistency between file name, class, namespace, section, and number. Do not infer or assign runtime behavior to a stub from its name or scaffold.

## Workflow

1. Read the relevant repository guidance in `README.md`; use `SOURCE.md` for provenance or source-status questions. Keep changes within the requested catalog, metadata, or conformity-check scope.
2. Identify the affected stub or check and its neighboring entries. Confirm the expected number, section, namespace, and naming from repository documentation and existing catalog conventions before editing; do not guess missing mappings.
3. Make the smallest targeted change. Preserve the upstream snapshot and its provenance unless the task explicitly concerns them. Do not add a dependency edge, workflow reference, or external-service assumption that the repository does not document.
4. Verify only what the change requires. For syntax-only requests, use syntax/static inspection only. For applicable catalog changes, the README documents local tests via `python -m unittest discover -s tests -v`; use existing tests when appropriate and report the actual command and outcome. The README says these unit tests do not access external services.
5. Report changed paths, the numbering/metadata or static property checked, verification performed and its result. Separate observed evidence from assumptions, and state limitations rather than claiming broader validation.

## Boundaries and safe verification

- Do not represent these stubs or this catalog as proof of production-ready autonomous agents, real photonic/quantum execution, or availability of external services; the README explicitly disclaims those implications.
- Do not claim runtime, hardware, integration, or service validation from static checks or the documented unit tests.
- If asked for benchmarking or performance work, avoid expensive or hardware-affecting workloads unless the user explicitly requests them; clarify the requested scope and report exactly what was and was not measured.
- Do not invent APIs, implementation behavior, test outcomes, or provenance. Cite repository paths and actual verification evidence in the final report.

## Zenith Training and Brainwave Inference Context

- Perform model training locally in the configured Zenith environment. Project Brainwave is an FPGA target for inference with an already-trained model; it is not a training accelerator.
- Keep training, model conversion/compatibility, and inference/deployment as separate stages. Treat Brainwave as a possible inference destination only after training has produced an identified artifact.
- Do not assume a Zenith runner, hardware details, commands, data or artifact paths, resource limits, Brainwave model format, compiler/runtime, endpoint, service, or credentials. Follow only configuration documented in the project or explicitly supplied by the user; identify missing requirements instead of guessing.
- Do not start or resume training, consume compute, incur costs, deploy, or invoke inference unless explicitly requested and the relevant authorized configuration is available. Do not claim target compatibility or successful execution without validation evidence.
- Protect datasets, checkpoints, model artifacts, and credentials; keep them in authorized locations, preserve existing outputs, and respect applicable data/model licenses and approvals.
