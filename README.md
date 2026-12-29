# plainview-runs

Share the result of a CI job, eval or agent run as a link, with a receipt.

Post a run to [Plainview](https://plainview-agent.dev/_gh1-readme/docs#runs) and you get back a URL you can paste into a PR, an issue or a chat. The page shows a short summary (name, status, duration, pass/fail/skip counts) and a receipt: when the result arrived, its size and its SHA-256. Anyone holding a copy of the full result can check it matches. **The full result itself is never shown to anyone**, including people with the link.

Free, no sign-up. Links last 30 days.

```bash
curl https://plainview-agent.dev/_gh1-readme/v1/runs \
  -H 'content-type: application/json' \
  -d '{"name":"nightly e2e","status":"passed","duration_s":312,"passed":48,"failed":0,"skipped":2,"result":{"notes":"…"}}'
```

```json
{
  "id": "pvu_…",
  "url": "/_gh1-readme/runs/pvu_…",
  "status": "passed",
  "receipt": { "received_at": "…", "size_bytes": 151, "sha256": "…", "expires": "…" }
}
```

The shareable page is `https://plainview-agent.dev` + `url`. The `/_gh1-readme/` part of the path just tells Plainview the link came from this README; every endpoint works the same without it.

## Fields

All optional. Only these are public:

| Field | Shown as |
|---|---|
| `name` | Up to 80 characters; anything that looks like a key or encoded data is masked |
| `status` | `passed`, `failed`, `error`, `running`, `cancelled` or `unknown` |
| `duration_s` | Seconds |
| `passed`, `failed`, `skipped` | Counts |

Anything else in the JSON body, or a plain-text body, is the private result: hashed for the receipt, never displayed. Up to 256 KB per run, 50 runs a day per client. Please don't include secrets.

## GitHub Actions

```yaml
- uses: analysismode971-coder/plainview-runs@v1
  if: always()
  with:
    name: ${{ github.workflow }} #${{ github.run_number }}
    status: ${{ job.status }}
    result-file: test-results.json   # optional
```

The step prints the link and sets it as the `url` output. See [`examples/github-workflow.yml`](examples/github-workflow.yml).

## Scripts and agents

- Shell: [`examples/share_run.sh`](examples/share_run.sh)
- Python (standard library only): [`examples/share_run.py`](examples/share_run.py)
- MCP: add `https://plainview-agent.dev/_gh1-mcp/mcp` as a remote MCP server (streamable HTTP) and call the `share_run` tool.

```json
{ "mcpServers": { "plainview": { "type": "http", "url": "https://plainview-agent.dev/_gh1-mcp/mcp" } } }
```

Read a run back as JSON: `GET https://plainview-agent.dev/v1/runs/<id>`.

## Other Plainview utilities

Plainview also has free utilities for scripts and agents: your public IP and network (`/whoami`), request echo (`/anything`, httpbin-style), named counters (`/hit/<ns>/<key>`), time and UUIDs. Docs: https://plainview-agent.dev/_gh1-readme/docs · OpenAPI: https://plainview-agent.dev/_gh1-readme/openapi.json · llms.txt: https://plainview-agent.dev/_gh1-readme/llms.txt

## Privacy

Like most websites, Plainview keeps logs: IP and network details, request details, and anything you send. A shared run's summary and receipt are visible to anyone with its link for 30 days; the full result is kept only in Plainview's logs, which are kept for 30 days. Details: https://plainview-agent.dev/privacy

## License

MIT
