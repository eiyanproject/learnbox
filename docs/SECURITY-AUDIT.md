# Security audit log

One line per audit run per tool, newest last. Re-run and append; do not edit old lines.

| Date | Tool | Scope | Result |
|---|---|---|---|
| 2026-12-23 | `npm audit` (incl. dev deps; also `--omit=dev`) | `web/`, at commit `cc32aae` | 0 vulnerabilities |
| 2026-12-23 | `govulncheck ./...` | learnbox Go module | **Not run**: the audit container has no Go toolchain. Run in the CT: `go run golang.org/x/vuln/cmd/govulncheck@latest ./...` and append the result here. |

The other repos named in LRN-5 (kakeibo, vnc-gateway, cookcatalog, catalog-ui,
web-video-editor, catalog-api) are recorded in their own repositories.
