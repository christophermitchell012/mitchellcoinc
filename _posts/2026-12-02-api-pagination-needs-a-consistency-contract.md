---
layout: post
title: "API Pagination Needs a Consistency Contract"
date: 2026-12-02 10:09:54 -0600
category: APIs + Developer Products
description: "API pagination needs stable ordering, explicit mutation rules, opaque cursor lifetimes, and a resumable checkpoint customers can trust."
read_time: 6 min
---

A customer starts listing 48,000 invoices. While its job follows page links, three new invoices arrive and one old invoice is corrected. The job finishes with 48,001 records. One invoice appears twice. Another is absent.

Every request returned `200`. The traversal still produced the wrong collection.

Pagination is often documented as a request parameter and a next-page token. For customers building exports, migrations, audits, and synchronizations, it is a consistency promise spread across many requests.

## Define the collection before dividing it

A page has no durable meaning until the API defines the ordered collection behind it.

State the default sort key, direction, and tie-breaker. A timestamp alone is rarely enough because several resources can share the same value. A stable order might use `created_at` descending and resource ID descending. Both fields belong in the comparison rule.

Also state which filters and authorization rules apply throughout traversal. If a customer changes a filter while reusing a token, reject the request instead of returning a plausible but unrelated page. If permissions change between pages, explain whether newly hidden resources disappear, the token fails, or the traversal continues against an earlier authorization view.

Google's AIP-158 requires otherwise-identical request arguments when a page token is reused. It also treats an empty next token as the only end-of-collection signal. Those details are not cosmetic. They keep the client from inventing termination and continuation rules.

Avoid presenting total count as exact when it is estimated or changing. A dashboard may tolerate a moving count. A reconciliation job may treat that number as proof that every item arrived. Label the semantic difference.

## Choose mutation behavior deliberately

Offset pagination is easy to explain. It is also vulnerable when rows are inserted or removed before the current offset. The same row can slide onto two pages, or a row can jump past the client's next request.

Cursor pagination can anchor continuation to the last observed sort values. That usually handles inserts better, but it does not settle every mutation question. A record can change its sort key. Previously visible records can be deleted. Corrections can move items across the cursor boundary.

Document one of three useful contracts:

1. **Live traversal:** every page reflects current data, so duplicates or omissions are possible and explicitly expected.
2. **Bounded traversal:** the first request fixes a high-water mark, and later pages exclude newer records while older records can still change.
3. **Snapshot traversal:** every page reads from one stable version of the collection until the snapshot expires.

The strongest contract is not always the right one. Snapshot storage can be expensive, and a live activity feed may value freshness over exact enumeration. The failure is leaving customers to discover the behavior during an audit.

I call the unannounced movement between page requests **collection slippage**. The API looks orderly one response at a time, while the full walk quietly loses its shape.

For work that must reproduce a complete dataset, connect pagination to [a defined snapshot boundary](/blog/2026/11/23/a-data-export-needs-a-snapshot-boundary/). The export and the API should not offer conflicting answers about what “all records” means.

## Make the continuation token a product object

A client should follow the server-provided continuation value rather than reconstructing the next request. GitHub exposes pagination relationships through `Link` headers and advises clients to use those links instead of building page queries manually. RFC 8288 defines the Web Linking model and the HTTP `Link` header serialization that supports relationships such as `next`.

Whether the value appears in a header or response body, keep it opaque. A token can encode or reference the sort position, filters, snapshot identifier, API version, tenant, and expiry without making those implementation details a client contract.

Opacity is not authorization. A token must not grant access to resources the current request cannot read. Bind it to the relevant tenant and query shape, protect its integrity, and perform normal authorization on every page request.

Publish the token lifetime. A three-day cursor is unusable for a weekly job that pauses after an outage. If expiration is necessary, return a stable error code, the expiry time when safe, and a restart strategy. Do not collapse an expired cursor, malformed cursor, and forbidden collection into one vague invalid-request message.

Version the token format internally. During a deployment, accept old and new formats for a bounded period so an in-progress traversal does not fail merely because the server changed between pages.

## Give long traversals a checkpoint

Clients should be able to persist progress without saving an entire response. Return a traversal identifier or receipt with the original query fingerprint, consistency mode, creation time, expiry, last successful cursor, item count observed, and completion state.

The receipt helps both sides answer practical questions. It shows whether the job reached the end token, restarted after expiry, or had two workers advancing the same traversal. It also records an API version change halfway through the work. A raw cursor alone does not provide that operational story.

Support bounded replay from the last confirmed checkpoint. If the API cannot guarantee exactly-once enumeration, give every resource a stable ID and document the deduplication rule. A customer should not have to treat an accidental duplicate as evidence that the underlying resource itself duplicated.

Measure abandoned traversals, cursor-expiration failures, repeated pages, empty intermediate pages, time to completion, items returned per page, and restarts by endpoint. Test concurrent inserts, deletes, sort-key edits, permission changes, API deployments, page-size changes, and retries after ambiguous network failures.

One more edge matters: an API may return fewer items than the requested page size before the end. AIP-158 permits that behavior. Therefore, page length must not be the completion signal. Only the documented absence of a continuation value should close the walk.

Pagination controls more than response sizing. It is how a product lets customers carry one collection across time, mutations, deployments, and failures. Define the order, name the consistency mode, protect and expire the cursor honestly, then leave a checkpoint that proves the walk finished.

## Sources

- [Using pagination in the REST API](https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api), GitHub Docs.
- [AIP-158: Pagination](https://google.aip.dev/158), Google API Improvement Proposals.
- [RFC 8288: Web Linking](https://www.rfc-editor.org/rfc/rfc8288.html), RFC Editor.
