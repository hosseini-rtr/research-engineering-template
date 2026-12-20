# Changes

In-flight OpenSpec changes live here. Each change is a directory:

```
openspec/changes/
└── <change-name>/       # kebab-case, e.g. add-spectral-filter
    ├── proposal.md      # why + what (capabilities contract)
    ├── specs/           # delta specs per capability
    ├── design.md        # how (decisions, risks) — when needed
    └── tasks.md         # implementation checklist with verification
```

Lifecycle: propose → review specs → implement tasks → verify
(`openspec validate`) → archive (`openspec archive`, moves the change
to `changes/archive/` and merges specs). A change with no spec-level
behavior change sets `skip_specs: true` in its `.openspec.yaml` instead
of inventing a requirement.

See `openspec/config.yaml` for project context and per-artifact rules,
and `docs/traceability.md` for requirement ID conventions.
