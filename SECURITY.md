# Template security

The example `hello_plugin.greet` only performs local string operations and does not access Postmaster data, sockets or credentials. This does **not** make a future arbitrary plugin ZIP safe.

Do not include real credentials, production URLs, decrypted files, emails or SQLite dumps in examples. Untrusted extension code must run only under the future restricted v10 runner and use permission-checked host APIs.

Report discovered security issues privately where possible. See https://github.com/the-code-learner/mail-task-mcp-server/issues/136.
