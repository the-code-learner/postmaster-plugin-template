# Developing a Postmaster plugin

Start with `plugin.yaml`, an independent source package and offline tests. Plugin IDs are globally unique, MCP tool names use the ID mapped from dots to underscores followed by `__`, and sidebar pages must live under `/dashboard/plugins/<plugin_id>/`.

A plugin MUST NOT directly import `postmaster.runtime`, read `/data`, use raw core SQLite, fetch internal mail credentials or share another plugin's storage. The future v10 Plugin Runner will mediate calls to host services with a non-forgeable plugin identity and enforce permissions.

Separate logical data access permissions (`knowledge.memories.read`, `files.shared.read`, `mail.identities.aliases`, etc.) from external-provider OAuth permissions. Identity masking, scopes, account/file/project selectors, read/write/delete and Internet egress require distinct approvals. New scopes introduced by a version update must be approved explicitly.

The full runtime RPC and signed ZIP spec remain under design in [PR #135](https://github.com/the-code-learner/mail-task-mcp-server/pull/135) and [#136](https://github.com/the-code-learner/mail-task-mcp-server/issues/136). Do not run community ZIP installation scripts in privileged CI.

Publishing (when supported): create an immutable release tag and archive; publish SHA-256/provenance; open an issue with the official [marketplace](https://github.com/the-code-learner/postmaster-plugin-marketplace), which retains approval control.
