# bedrock-raw-fetch fixture

**Source:** Hand-crafted for this benchmark — not vendored from any upstream. Modeled on typical AWS Bedrock + raw-HTTP usage patterns.
**License:** Apache-2.0 (this fixture only; see `LICENSE`). Standard Apache-2.0 boilerplate retrieved from https://www.apache.org/licenses/LICENSE-2.0.txt.
**Scope:** AWS Bedrock detection via two paths: (1) SDK v3 `BedrockRuntimeClient.send(InvokeModelCommand | ConverseCommand)` calls, (2) raw `fetch()` against `bedrock-runtime.<region>.amazonaws.com` URLs. Pairs with A2 (raw HTTP detection) and A7 (AWS host attribution).

## Structure

```
bedrock-raw-fetch/
  LICENSE                     # Apache-2.0
  FIXTURE.md                  # this file
  expected.json               # 4 expected endpoints, 0 expected findings
  package.json                # declares @aws-sdk/client-bedrock-runtime (not installed)
  tsconfig.json               # strict TS stub
  src/
    index.ts                  # entry; orchestrates summarize + answer flows
    bedrock-client.ts         # AWS SDK v3 client + InvokeModelCommand/ConverseCommand wrappers
    raw-fetch-client.ts       # Hand-rolled fetch() against bedrock-runtime endpoints
    summarize.ts              # Uses SDK path via bedrock-client
    answer.ts                 # Uses raw-fetch path
    retry.ts                  # Exponential-backoff retry helper (used by SDK callers)
    config.ts                 # Region, model IDs, URL builders
    types.ts                  # Request/response types
    auth.ts                   # SigV4 stub (header-shape only; no real signing)
    routes/api.ts             # HTTP route handler that dispatches to summarize/answer
    utils/json.ts             # JSON encode/decode helpers
    utils/log.ts              # Logger stub
```

12 TypeScript files, 4 expected endpoints (2 SDK + 2 raw-fetch), 0 expected findings.

## Why this fixture exists

Exercises two AWS Bedrock detection paths that must coexist in the scanner:

1. **SDK pattern** — `provider-bedrock.ts` detects `.send(new InvokeModelCommand(...))` style chains and attaches `aws-bedrock` directly via the SDK matcher.
2. **Host attribution** — raw `fetch()` calls to `bedrock-runtime.us-east-1.amazonaws.com/...` URLs must be attributed to `aws-bedrock` via `lookupHost()` in the fingerprints registry, NOT misclassified as generic "aws" or "unknown".

The fixture also includes a SigV4 stub and an exponential-backoff retry helper so the surrounding code looks plausibly real — this discourages the scanner's waste heuristics from latching onto trivial patterns.

## Annotation notes

- All four endpoint annotations use `method: "client.send"` (SDK) or `method: "fetch"` (raw HTTP) to match the scanner's `methodSignature` output exactly, as confirmed by a sanity-check scan.
- No findings are annotated. The scanner currently emits some `batch` and `rate_limit` findings on this fixture, but they are file-scope co-occurrence heuristics rather than true sequential-batch or missing-backoff patterns — the actual code uses separate functions and exponential backoff. Annotating them as true positives would inflate precision unfairly.
- Raw-fetch URLs are intentionally written as string literals (not template-string interpolation) so the AST scanner's `extractUrlFromArgs` can hand them to `lookupHost()`. The `bedrockInvokeUrl()` helper in `config.ts` exists as realistic-looking code but is not used at the actual `fetch()` call site.
