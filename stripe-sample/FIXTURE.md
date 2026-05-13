# stripe-sample fixture

**Source 1:** https://github.com/stripe-samples/checkout-one-time-payments @ `1103d503217ba7d29f2b75a77056ad90acee0cba` (commit date 2026-05-01)
**Source 2:** https://github.com/stripe-samples/subscription-use-cases @ `fb6e9d4a01bcbaea17eb3ad686e0e97e79f1def2` (commit date 2026-05-01)
**Source 3:** https://github.com/stripe-samples/accept-a-payment @ `a562e27f6fd2045d8c1bfb6744dab24a755f1777` (commit date 2026-05-06)

**License:** MIT (`LICENSE` preserved at `stripe-sample/LICENSE`, copied verbatim from `stripe-samples/checkout-one-time-payments`. The `stripe-samples/subscription-use-cases` and `stripe-samples/accept-a-payment` upstreams are also MIT under the same Stripe, Inc. copyright.)

**Scope:** Stripe Node SDK usage drawn from four official Stripe sample servers plus a hand-added config file containing object-literal strings shaped like SDK method chains. Exercises A6 — the scanner should detect the SDK call sites (`stripe.checkout.sessions.create`, `stripe.subscriptions.update`, `stripe.paymentIntents.create`, etc.) and **NOT** flag any of the dotted strings inside `src/config/methods.js`.

## Files vendored

- `src/server.js` — verbatim copy of `server/node/server.js` from `checkout-one-time-payments`. Checkout-session creation, price retrieval, webhook handler.
- `src/subscriptions/server.js` — verbatim copy of `fixed-price-subscriptions/server/node/server.js` from `subscription-use-cases`. The richest file: customers, subscriptions CRUD, invoice preview, and a webhook handler that calls `paymentIntents.retrieve` then `subscriptions.update`.
- `src/usage-based/server.js` — verbatim copy of `usage-based-subscriptions/server/node/server.js` from `subscription-use-cases`. Exercises newer-API surfaces: `billing.meters.create`, `v2.billing.meterEvents.create`, `prices.create`.
- `src/custom-payment-flow/server.js` — verbatim copy of `custom-payment-flow/server/node/server.js` from `accept-a-payment`. Stripe SDK calls: `tax.calculations.create`, `customers.create`, `paymentIntents.create`, `paymentIntents.retrieve`. Also contains `stripe.webhooks.constructEvent`, which is local signature verification (no HTTP) and intentionally not annotated.
- `src/config/methods.js` — **hand-added, NOT vendored**. Contains arrays and object literals whose string values are shaped like Stripe SDK method chains (e.g. `"charges.create"`, `"checkout.sessions.create"`, `"subscriptions.del"`). No `stripe` symbol is in scope and no call expressions appear. Tests A6: the scanner should produce zero detections for this file.
- `LICENSE` — MIT license from the upstream `checkout-one-time-payments` root.

## Why this fixture exists

Stripe is one of the highest-value providers for ReCost users (real per-request costs, large SDK surface). The benchmark needs a fixture that (1) covers a representative slice of the Stripe Node SDK pulled from genuine Stripe-authored sample code, and (2) deliberately includes string-data that *looks* like SDK calls so the false-positive rate of the regex/AST scanner can be measured. The expected.json deliberately annotates **zero** endpoints in `src/config/methods.js` — any detection the scanner emits there counts against precision.
