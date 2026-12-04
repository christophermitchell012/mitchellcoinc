---
layout: post
title: "API Errors Need a Stable Failure Contract"
date: 2026-12-04 10:27:39 -0600
category: APIs + Developer Products
description: "API errors need stable machine identities, outcome certainty, retry guidance, field-level context, and evidence that lets customers recover safely."
read_time: 6 min
---

A customer submits an order and receives `500 Internal Server Error`. The response says, “Something went wrong.” The customer cannot tell whether the order failed, succeeded, or is still running.

Its integration retries. Two orders appear.

An API error is not merely a description of failure. It is a product decision about what the client can safely do next.

## Give every failure a durable identity

HTTP status codes describe broad protocol outcomes. They do not distinguish an expired business approval from a missing inventory item, a blocked account, or a write that violated a version check.

Return a stable machine-readable problem type or reason for each condition that requires different client behavior. Keep the human message separate. Product teams should be able to improve wording and localization without breaking integrations that matched yesterday's sentence.

RFC 9457 defines a standard Problem Details object for HTTP APIs. Its `type` member identifies the problem class, while `title` and `detail` help people understand the class and the specific occurrence. The specification warns clients not to parse the human-readable detail for structured information.

Google's AIP-193 makes the same product boundary explicit through `ErrorInfo`. A reason and domain form the machine identity, while metadata carries request-specific context. That separation gives client code something stable to branch on.

Publish an error catalog. Each entry should include the machine identity, HTTP or RPC status, meaning, likely causes, safe client action, retry policy, relevant fields, and documentation link. Version removals and semantic changes as compatibility events, not copy edits.

I call an API where the same status produces several undocumented recovery paths **failure roulette**. The client can only guess which next move will make the situation worse.

## State whether the operation happened

The most important error field for a write is often its outcome certainty.

Use explicit states such as rejected before execution, committed, processing, rolled back, and unknown. A validation failure can usually promise that no state changed. A timeout after the server began work may leave the result uncertain. Those conditions should not share one generic error body.

When the outcome is unknown, return a request identifier and a status lookup path. Support idempotency keys on operations that customers may need to repeat. This is the same product obligation behind [an idempotency contract for agent tools](/blog/2026/10/26/ai-agent-tools-need-an-idempotency-contract/): repeated transport does not have to mean a repeated business effect.

Batch endpoints need item-level outcomes. Report which items committed, which failed before execution, which remain uncertain, and which can be retried. A single `400` for a five-thousand-item import throws away the boundary customers need for recovery.

Keep sensitive implementation details out of responses. Stack traces, database names, internal hostnames, query fragments, and secrets belong in protected diagnostic systems. The public error can expose a correlation identifier that support tools use to find those details.

## Make retryability a first-class field

Clients should not infer retry safety from the first digit of a status code. Some server failures are transient. Others indicate a deterministic bug or an uncertain write that demands a lookup before another attempt.

Return a retry classification such as never, after correction, after a specified delay, after system state changes, or safe with the same idempotency key. Include `Retry-After` when the server has a meaningful lower bound. Document backoff, jitter, maximum attempts, and the point where the client should surface the failure to an operator.

Google's AIP-194 illustrates why method semantics matter. It recommends automatic retry only when repetition cannot cause unintended state changes, and it treats many familiar codes as non-retryable without a higher-level recovery decision. A code alone does not make an operation safe to repeat.

Connect retries to the governing rate-limit recovery contract only when the failure is actually a depleted budget. Capacity protection, concurrency control, dependency outage, and invalid input require different client behavior even when several appear during the same traffic spike.

Record retry attempts under one operation identifier. Otherwise, support sees five unrelated failures and cannot reconstruct the customer's recovery sequence.

## Point to the exact correction

Validation errors should identify every safe-to-report field that needs attention. Use a stable path such as a JSON Pointer, a machine reason, the rejected constraint, and a concise resolution. Do not require clients to extract `email` from a sentence that may later be translated.

Return multiple field problems when the customer can correct them together. Reserve one primary problem identity for the overall response, then attach structured field details. This keeps protocol semantics coherent while reducing repeated edit-submit cycles.

Precondition failures need current-state context. If a resource version is stale, provide the expected and observed version when disclosure is safe. For a workflow step that is out of order, identify the allowed next states. When permission is missing, distinguish lack of authority from absence of the resource without leaking protected existence.

Error documentation is part of the runtime surface. Link directly to the matching catalog entry, keep examples synchronized with production, and test every documented shape in contract tests. Monitor unknown error reasons, missing correlation IDs, schema drift, retries after non-retryable failures, and clients still parsing message text.

Measure recovery, not error volume alone. Track time from failure to successful completion, duplicate effects after retries, abandoned operations, support contacts by reason, errors without a documented action, and outcome-unknown writes that never reach a resolved state.

A useful error response narrows uncertainty. Name the condition, say whether work happened, state the safe next action, identify the correctable fields, and leave enough evidence for the customer and support team to resolve the occurrence without guessing.

## Sources

- [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html), RFC Editor.
- [AIP-193: Errors](https://google.aip.dev/193), Google API Improvement Proposals.
- [AIP-194: Automatic Retry Configuration](https://google.aip.dev/194), Google API Improvement Proposals.
