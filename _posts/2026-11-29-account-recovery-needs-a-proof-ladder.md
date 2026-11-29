---
layout: post
title: "Account Recovery Needs a Proof Ladder"
date: 2026-11-29 10:06:44 -0600
category: Security + Product
description: "Account recovery should match proof to account risk, constrain restored access, revoke attacker footholds, and leave a clear record of every recovery decision."
read_time: 6 min
---

A customer loses a phone on Friday night. The replacement arrives Monday. By then, a support agent has changed the account email after checking an address, a birth date, and the last four digits of a card.

The customer is relieved. An attacker would be delighted.

Account recovery is a second entrance to the product. It often receives less design attention than sign-in even though it can replace the credentials that protect money, private data, devices, or administrative authority.

## Match the proof to what can be recovered

Recovery should not be one universal form. Start by listing what a recovered account can see and do.

A recipe account and a payroll administrator do not need the same evidence. Risk rises with stored value, regulated data, irreversible actions, delegated authority, and the number of other people affected. The recovery path should rise with it.

Build a proof ladder. A low-risk account might accept one established email channel. A higher-risk account could require two independent methods, an existing authenticator, a saved recovery code, or repeated identity proofing. Do not count two messages sent to the same compromised inbox as two forms of evidence.

NIST recognizes saved codes, issued codes, recovery contacts, and repeated identity proofing as distinct recovery methods. Its AAL2 guidance requires either two codes obtained through different methods, one code plus an existing single-factor authenticator, or repeated identity proofing.

That is a useful product model even outside regulated identity systems. Recovery confidence should come from independent evidence, not a longer questionnaire filled with facts that may be public or stolen.

Separate identity confidence from account authority. A person may prove who they are without proving that they still control a particular business account. Team ownership, employment status, legal holds, and delegated administrators may need separate checks. The product should show which question each piece of evidence answers.

## Treat recent changes as suspicious context

An attacker who already has a session may replace the recovery email, add a phone number, enroll a new authenticator, and then use those changes to appear legitimate.

Record when every recovery address, authenticator, passkey, and trusted contact was added. During a risky recovery, prefer evidence that predates the suspected compromise. Show support staff the age and provenance of each factor instead of presenting every factor as equivalent.

I call the sudden drop from strong daily authentication to weak support questions a **recovery cliff**. The account is difficult to enter normally but easy to inherit through an exception.

Passkeys do not remove this problem. The FIDO Alliance notes that device-bound passkeys still need backup authenticators or alternative recovery paths, and that recovery should not depend on factors weaker than the credential being restored.

Support access needs the same discipline. If an agent participates, use the bounded, dual-attribution workflow described in [admin impersonation should never look normal](/blog/2026/11/15/admin-impersonation-should-never-look-normal/). The agent should collect evidence and advance a case, not silently become the customer.

## Restore authority in stages

Successful proof does not have to restore every capability immediately.

Create a limited recovery session first. Let the verified person bind a new authenticator, inspect recovery channels, and remove unauthorized factors. Block high-consequence actions until the recovery state is complete.

Make every intermediate state visible. Useful states include requested, evidence pending, under review, cooling off, authenticator binding, access restricted, completed, denied, and repudiated. Give each state an owner, allowed actions, expiration rule, and next step. A support ticket marked open is not a recovery model.

For sensitive accounts, use a cooling-off period before changes to payout destinations, private-data exports, ownership, API keys, or administrative roles. Notify established channels during that interval. Provide a clear route to stop the process without giving an attacker a new denial-of-service tool. Explain the remaining wait in specific local time, not a vague security message.

OWASP recommends that recovery tokens be random, securely stored, single use, and time limited. It also warns that a password reset alone may leave an attacker in control through an active session, changed recovery information, or an added MFA method.

Completion therefore needs cleanup. Revoke existing sessions when compromise is plausible. Invalidate unused reset links and codes. Remove unrecognized authenticators, review API tokens and connected applications, and rotate recovery material that was consumed.

## Leave a recovery receipt

Recovery is a security event and a customer-support event. Both teams need the same record.

The receipt should identify the case, claimed account, methods offered, evidence used, factors rejected, support actors, policy version, waiting periods, restored capabilities, revoked sessions, removed authenticators, notifications, timestamps, and final outcome. Store sensitive evidence by reference or redacted form rather than copying documents into a general support note.

Send the customer a plain-language summary through established channels. Include when recovery happened, what changed, which sessions ended, and how to report an unauthorized event. A message that only says “your password changed” is too narrow.

Measure successful recovery, abandonment, time to regain essential access, manual-review rate, false rejection, later fraud, repudiated recoveries, session-revocation failures, and support overrides. Segment those measures by assurance tier and recovery method.

Test lost phones, inaccessible email, stolen active sessions, recently changed phone numbers, expired codes, duplicate submissions, compromised support accounts, and a customer who regains an old authenticator midway through review. Include the awkward cases. They are the product.

A trustworthy recovery system does more than reopen the door. It proves who should enter, limits what happens next, removes the intruder footholds, and explains the result.

## Sources

- [Digital Identity Guidelines: Authentication and Authenticator Management](https://pages.nist.gov/800-63-4/sp800-63b.html), National Institute of Standards and Technology.
- [Forgot Password Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html), OWASP Foundation.
- [Displace Password and OTP Authentication with Passkeys](https://fidoalliance.org/white-paper-displace-password-otp-authentication-with-passkeys/), FIDO Alliance.
