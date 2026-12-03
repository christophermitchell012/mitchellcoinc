---
layout: post
title: "Audit Logs Need a Tamper-Evidence Contract"
date: 2026-12-03 10:27:53 -0600
category: Security + Product Operations
description: "Audit-log products need durable attribution, sequence integrity, protected retention, and exports that independently reveal missing or altered evidence."
read_time: 6 min
---

An administrator removes a user's access on Monday. On Thursday, the user disputes it. The audit screen shows the change, but the administrator also had permission to delete logs and the export contains no proof that rows are missing.

The product has a history. It does not have trustworthy evidence.

Audit logs earn their name only when customers can establish who acted, what changed, when it happened, where the event originated, and whether the record remained intact afterward.

## Record the action at the authority boundary

The best audit event is created where the product decides that an action is authorized and commits its effect. A browser click is intent. A gateway request is traffic. Neither proves that the underlying change succeeded.

Capture the authenticated actor, effective role, tenant, action, target type and identifier, outcome, event time, request or transaction ID, source channel, and relevant policy version. For sensitive changes, record safe before-and-after facts without copying secrets or entire customer records into the log.

Attribution needs two identities when one person acts as another. Support staff using impersonation, a delegated administrator, and an automation working for a user should not collapse into one actor field. Preserve both the initiating principal and the effective principal. This follows the same boundary behind [making admin impersonation unmistakable](/blog/2026/11/15/admin-impersonation-should-never-look-normal/).

Service accounts need ownership and credential context. Record the application, credential identifier, and human or team owner known at event time. Later ownership changes should not rewrite the historical event.

OWASP's logging guidance describes the application's advantage here. Application code knows the identity, role, permissions, target, action, and outcome that infrastructure logs often cannot reconstruct. That is why a generic web-server access line is not a substitute for an application audit event.

## Make deletion and silence visible

Append-only storage helps, but immutability is not a complete product promise. A privileged operator may delete an entire partition, stop the producer, alter a retention rule, or route one class of events away from the protected store.

Give every event a monotonically increasing sequence within a defined stream. Add cryptographic links or signed checkpoints that let a verifier detect modification, reordering, replay, and missing records. Store verification material under a different authority boundary from the application operators whose activity is being recorded.

RFC 5848 offers a useful model for signed syslog. Its mechanism adds origin authentication, message integrity, replay resistance, sequencing, and detection of missing messages. A product does not have to copy that protocol to adopt the underlying customer promise.

I call a log that looks complete because the gaps are invisible **evidence theater**. It reassures the viewer without allowing the viewer to challenge the record.

Surface gaps as first-class states. Show an expected sequence range, received range, last verified checkpoint, producer heartbeat, and verification result. Alert when logging stops, a signature fails, or retention changes. The absence of an event is useful only when the system can prove it was watching.

Logging controls belong in the log too. Record changes to event coverage, verbosity, destinations, retention, export policy, signing keys, and reader permissions. Do not permit required security events to be disabled through an ordinary workspace setting.

## Separate evidence from sensitive payloads

Audit logs often become a shadow database. Teams copy request bodies, tokens, email addresses, support notes, and configuration documents into an event because storage is cheap and future investigations are uncertain.

That habit increases breach impact and makes legitimate access harder to govern. Record stable identifiers, classifications, safe deltas, and hashes when the investigation does not require full content. Mask or exclude passwords, session identifiers, access tokens, encryption keys, regulated personal data, and secret query parameters.

Define field-level access in the viewer and export. A security investigator may need source IP and device context. A workspace administrator may need the action and outcome but not personal data. Search, view, and export actions should create their own audit events.

Retention must be explicit by event class. Customers need the active retention period, archive period, deletion method, legal-hold behavior, and any plan-dependent limits before an incident occurs. A twelve-month compliance claim is misleading if high-volume events disappear after thirty days.

NIST SP 800-92 frames log management as an enterprise process, not a file format. Collection infrastructure, storage, analysis, retention, and operational responsibilities all contribute to whether logs remain useful. Product interfaces should expose those responsibilities instead of hiding them behind a download button.

## Export a verifiable evidence package

A CSV export may be convenient for analysis, but it cannot prove its own completeness. Offer an evidence package with the records, schema version, query and time range, tenant and stream identifiers, export time, sequence boundaries, record count, file hashes, checkpoint or signature material, and verification instructions.

Keep display time separate from evidence time. Preserve the original event timestamp with offset, the server receipt timestamp, and documented clock quality when sources can operate offline or with skew. Let the viewer choose a display timezone without rewriting exported values.

The export should declare filtered or redacted fields. It should also identify late-arriving events, unresolved gaps, unverifiable segments, and retention boundaries. A green “Export complete” message cannot erase those qualifications.

Test the evidence path under pressure. Disable a producer, delete a storage segment, replay an event, change a clock, rotate a signing key, revoke an investigator midway through export, and restore an archive. Verify that gaps remain visible and the package still validates outside the product.

Measure event-ingestion delay, unverified segments, sequence gaps, logging downtime, failed signature checks, retention-policy changes, export completion time, and access to sensitive audit fields. Track whether investigations can connect a disputed action to a verified record without joining five unrelated systems.

An audit log should survive doubt. Capture the decision where it becomes real, preserve dual attribution, expose silence and tampering, constrain sensitive data, and ship enough verification material for the customer to test the evidence independently.

## Sources

- [Guide to Computer Security Log Management](https://csrc.nist.gov/pubs/sp/800/92/final), National Institute of Standards and Technology.
- [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet), OWASP Cheat Sheet Series.
- [RFC 5848: Signed Syslog Messages](https://www.rfc-editor.org/rfc/rfc5848.html), RFC Editor.
