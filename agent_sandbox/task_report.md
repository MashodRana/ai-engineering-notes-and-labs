# Migration Briefing: Single Script → Python Package

**Audience:** Software team
**Scope:** Migrating a small Python application from a single script into a proper package structure
**Format:** Briefing (risks, steps, recommendation)

---

## Risks

1. **Broken imports and runtime failures.** Moving code into modules changes import paths; missed or circular imports will only surface at runtime, potentially late in the cycle or in production.

2. **Disrupted entry points and workflows.** Scripts, cron jobs, CI pipelines, and teammates may invoke the old script directly (e.g., `python app.py`). If the invocation path isn't preserved or replaced, existing workflows silently break.

3. **Dependency and environment drift.** Restructuring often coincides with introducing tooling (setup/pyproject, editable installs). Poorly declared dependencies or missing version pinning can lead to "works on my machine" issues.

---

## Recommended Steps

1. **Define a minimal package layout and entry point.** Create a src-style layout (e.g., `src/myapp/` with `__init__.py`, `__main__.py`) and expose the old behavior via a console entry point (`myapp = myapp.cli:main`) in `pyproject.toml`.

2. **Move code incrementally, with tests guarding each move.** Split functionality into modules one at a time; add a small test suite (even smoke tests) before and after each move so regressions are caught immediately.

3. **Deprecate, don't delete, the old script.** Keep the original script as a thin shim that forwards to the new package for one release cycle, and update documentation, CI, and deployment commands to the new invocation.

---

## Final Recommendation

Proceed with the migration, but do it **incrementally behind a compatibility shim**: package structure first, tests guarding each move, and the old script kept as a forwarding wrapper for at least one release. This keeps all existing workflows working while the team validates the new structure, making the migration low-risk and easy to roll back if needed.