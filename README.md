# Postmaster Plugin Template

A starter repository for developing **independent Postmaster MCP extensions**. Use **GitHub → Use this template** after the repository is marked as a template in GitHub Settings.

**Status: experimental scaffold, not an installable v10 plugin.** This project runs offline tests for its own handler and validates the proposed manifest format. Postmaster 9.x does not support plugin ZIP installation; v10's plugin runner and permission enforcement are under development.

## Getting started
1. Replace `com.example.hello` with your own globally unique plugin ID in `plugin.yaml` and rename its MCP tool namespace and sidebar route.
2. Update the display name, version and the exact Postmaster internal permissions your code really needs.
3. Implement your business logic in `src/hello_plugin/`; keep it independent of Postmaster's internal runtime and database.
4. Run `python -m unittest discover -s tests -v` locally.
5. Produce a versioned source ZIP only after the stable runner/manifest spec is published. **The included sample is not yet a signed/approved production plugin.**
6. Submit the repo, release asset, SHA-256, license and requested permissions through the [marketplace Issue Form](https://github.com/the-code-learner/postmaster-plugin-marketplace/issues/new/choose).

## Contents
- `plugin.yaml`: declarative manifest with plugin-owned MCP and sidebar namespaces.
- `src/hello_plugin/`: harmless offline logic; no network, email, files or host SQLite access.
- `tests/`: executable offline tests and minimal manifest lint.
- `.github/workflows/ci.yml`: repeatable public CI without privileged tokens.
- `docs/plugin-development.md`: design principles, permissions and release process.
- `docs/security.md`: safe runtime expectations and limitations.

## Permission model
Permissions expressed in `plugin.yaml` are **requests, never grants**. The user must approve a new or broadened internal-data permission after install/update. Private plugin storage may be available by default, but cross-plugin storage, Postmaster memories, Stored Files, email identities, tracking, structured SQLite and Internet are denied unless expressly authorized. See [SDK](https://github.com/the-code-learner/postmaster-plugin-sdk) and [RFC #128](https://github.com/the-code-learner/mail-task-mcp-server/issues/128).

## Compatibility
Core >=10 only **when** the finalized plugin API/runner is released. This sample intentionally avoids claiming the v10 executable loader already exists.

## License
Apache-2.0; see [LICENSE](LICENSE).
