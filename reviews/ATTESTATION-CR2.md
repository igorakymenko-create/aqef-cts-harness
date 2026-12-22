# Attestation of the CTS 1.8 review records for 1.0-CR2

I, Igor Akymenko, owner of the AQEF project and of this repository, attest the following.

## The records

`reviews/cr2-reviews.json` holds the 18 records the harness applies, one for each Inspection and
Declaration test of the capabilities the engine claims. 16 decide PASS and 2 NOT_APPLICABLE (CT-API-003, CT-REL-036). They are against CTS
1.0-CR2.

`reviews/cr2-reviews-superseded.json` holds the five earlier records that these replace:

| Record | Decision | What followed |
|---|---|---|
| `dec-029-cr2-1` | FAIL | `pass_rate` had no definition in the engine's documentation. Added in slice 18.6 |
| `dec-029-cr2-2` | FAIL | Slice 18.6 had removed the sentence saying that resource values are means. Restored in slice 18.7 |
| `asm-017-cr2-1` | FAIL | Two causes. The documentation did not say that a check calling a model must be a Judge: added in slice 18.6. The test asked every implementation to prevent what none can see in a remote plugin: **the test was revised**, as CTS 0.6 states |
| `plg-005-cr2-1` | FAIL | The documentation described what is enforced only in pieces. Collected in slice 18.7. The test was not changed |
| `rel-036-cr2-1` | NOT_RUN | The documentation was unclear about KPIs, and the pack lacked `PLUGINS.md`, our error. Both corrected |

Each of these tests was decided again by the reviewer that had decided it first, in a new
conversation, from a pack that did not mention the earlier decision.

## The reviewers

1. **Who.** OpenAI GPT-6 (Thinking) in the ChatGPT app, 10 tests; Google Gemini (Auto) in the
   Gemini app, 8 tests. The model names in the records are the ones the reviewers gave:
   `gpt-6`, `gemini`, and once each `gemini-2.5-flash` and `gemini-2.5-pro`. In Auto mode, I cannot confirm the exact
   Gemini model. Neither can sign or hold an account, so I sign for them.
2. **What they were given.** For each test: its text and what it refers to, CTS 1.8, extracts of
   the specification, the engine's documentation, and the harness evidence of the run named
   below. They were told to decide only from the pack, to look for contradictions, and to
   record an ambiguity rather than resolve it.
3. **One review that did not take place.** Gemini first received 7 tests in one large pack, could
   not read all of it, said so, and gave no decision. It then received smaller packs.
4. **How independent they are.** They did not see the engine's or the harness's development. They
   are not independent of the engine's authors in every sense:
   - the engine was written mostly by OpenAI Codex, of the same company as GPT-6;
   - Google Gemini, in Antigravity, wrote the first part of the engine in October 2026 (I have
     no exact list of the slices) and slices 18.6 and 18.7, which are documentation apart from
     one string and one test.
   So each reviewer decided tests that rest partly on text a model of its own company wrote.

**Correction.** `ATTESTATION-ABD.md`, `ATTESTATION-CI.md`, `ATTESTATION-CLI-SDK.md`, and
`ATTESTATION-PLG.md` say that Codex wrote the engine or its CLI, and that Gemini did not write
the engine. The first part of the engine was written by Gemini, as stated above. The decisions
in those records are not changed.

## The evidence

| Run | Engine | Tests decided on it |
|---|---|---|
| `r261221223305` | slice-18.5 (`f90e246`) | CT-ABD-007, 008, CT-API-003, CT-ASM-010, CT-DEC-009, 021, CT-EXE-009, CT-REL-023, 027, CT-SDK-001, CT-TTP-002 |
| `r261222075709` | slice-18.6 (`a11e846`) | CT-ASM-017, CT-PLG-002, 007, CT-REL-036 |
| `r261222084729` | slice-18.7 (`48132dc`) | CT-DEC-029, CT-PLG-005 |
| `r261222180433`, from GitHub Actions run 51130652098 | slice-18.7 (`48132dc`) | CT-REL-037 |

The records are applied in run `r261222101829`, on the published 1.0-CR2. It regenerates the
evidence, so identifiers differ from those the reviewers cite; the runs above are kept.

Slices 18.6 and 18.7 change no Gate, Result, or Execution. Where a document cited in the first
two rows changed after its review, text was added or made more exact; I know of no change that
contradicts what the reviewer relied on.

## What I changed in the records

5. **`signed_at`.** Set to the time I received each answer.
6. **Quotation marks.** In `ttp-002-cr2-1` and `plg-005-cr2-1`, quotation marks inside a note were
   escaped, because the answer was not valid JSON without it. In `plg-005-cr2-1`, the backquotes
   of the statement, lost when the answer was copied, were restored from the test. No word was
   changed.
7. **Nothing else.** In `sdk-001-cr2-1`, the reference `doc://CLI.md#operations` names no heading
   of that file; the reviewer means its table of commands. It is left as written.
   `signature_ref` reads `pending://owner-attestation`. The commit that adds this file and the
   records is their signature (Harness Contract §13).
