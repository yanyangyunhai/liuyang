---
name: nature-shared
description: Internal shared-reference support package for the nature-* suite, including common manuscript definitions and chemistry-wide scope, evidence, nomenclature, safety, and integrity rules. Do not invoke it as a standalone user workflow. Load only the exact file requested by another Nature skill.
---

# Nature Shared References

Use this package only as a dependency of another installed Nature skill.

- Load the exact referenced file; do not preload the whole package.
- Treat `core/`, `chemistry/`, and `journal-formats/` as shared definitions, not standalone workflows.
- Return to the requesting skill for task logic, output format, and final QA.
