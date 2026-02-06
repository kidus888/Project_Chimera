# MCP Tooling Strategy

## Current State
Configured MCP servers in `.vscode/mcp.json`:
- `filesystem-mcp` (stdio via `npx @modelcontextprotocol/server-filesystem`)
- `git-mcp` (stdio via `npx @modelcontextprotocol/server-git`)
- `tenxfeedbackanalytics` (existing HTTP server)

## Recommended MCP Servers To Configure
These MCP servers would materially improve development speed, safety, and traceability. Configure the subset that matches your setup.

1. `filesystem-mcp` (configured)
   - Purpose: safer, structured file read/write operations and directory browsing.
   - Why it helps: reduces accidental edits and improves traceability of file operations.
   - Suggested scope: repo root only.

2. `git-mcp` (configured)
   - Purpose: version control operations (status, diff, commit, log) via MCP.
   - Why it helps: enables structured review of changes and safer VCS actions.
   - Suggested scope: repo root; read/write allowed for staging and commits.

3. `search-mcp` (not configured)
   - Purpose: indexed code search and symbol lookup.
   - Why it helps: faster discovery of relevant code paths than raw grep.

4. `docs-mcp` (not configured)
   - Purpose: local documentation index (product specs, ADRs, design docs).
   - Why it helps: improves spec alignment and reduces incorrect assumptions.

## Configuration Notes
- Keep MCP server access scoped to the repo.
- Prefer read-only scopes for docs/search servers.
- Maintain a minimal set to reduce overhead and surface area.

## Next Steps
1. Verify `npx` is available so the configured stdio servers can start.
2. Add `search-mcp` once the codebase is indexed.
3. Add `docs-mcp` when docs are centralized and stable.
