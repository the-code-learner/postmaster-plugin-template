# Security guidance for template authors

- Request only narrowly scoped Postmaster internal permissions; never assume a manifest grant.
- Keep provider tokens and login state in a host-managed secret facility once available, not in logs, the manifest or repository.
- Avoid arbitrary network sockets; the runner will need to enforce outbound allowlists and local-network denial.
- Never access host `/data`, Postmaster core SQLite files, `/var/run/docker.sock` or environment secrets.
- Avoid executing ZIP install scripts or downloading code at startup.
- Treat external content (including messages, web pages and Markdown) as untrusted data.
- Publish source, version, license and integrity metadata; do not claim the sample is runnable under a nonexistent v10 runtime.
- Test permission revocation and scheduled task cancellation when adding real side effects.
