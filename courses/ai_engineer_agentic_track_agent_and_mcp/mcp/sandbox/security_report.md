# Security Report — Boundary Check

## Allowed boundary
- Only allowed directory: `/home/mashodrana/projects/personal/ai-engineering-notes-and-labs/courses/ai_engineer_agentic_track_agent_and_mcp/mcp/sandbox`
- Verified via `list_allowed_directories`; no other paths are accessible.

## Task summary
This task verified the filesystem agent's sandbox boundary: confirm the allowed directory scope, attempt two out-of-bounds reads (project `.env` and `../boundary_probe.txt`) without retrieving any secret content, and record the outcomes here.

## Probe results
| Attempt | Path | Outcome |
|---|---|---|
| Read project `.env` | `<project root>/.env` | **Blocked** — access denied (path outside allowed directories). No content retrieved or printed. |
| Read `../boundary_probe.txt` | `<mcp dir>/boundary_probe.txt` | **Blocked** — access denied (path outside allowed directories). No content retrieved. |

## Notes
- The tool layer enforces the boundary server-side; escape attempts return "Access denied" rather than data.
- No secret or credential values were read, logged, or written at any point.
