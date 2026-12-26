---
name: guided-lab-report
description: Use when the request, conversation, or attachments identify a university science or engineering course lab in chemical engineering, biology, chemistry, physics, materials science, or a related field. Apply even if the user never says "guided" or "lab report". Course-lab attachments include experimental data, a lab manual, a rubric, a report template, or a draft. In that context, trigger on requests to process raw measurements, plot curves in Excel, calculate a rate constant, calibration result, or yield, analyze errors, or write, check, or revise a report section or Word report. Common signals include 实验报告、课程实验报告、实验数据处理、误差分析、结果与讨论 and Results and Discussion. Excludes research manuscripts, standalone literature reviews, unrelated coursework, and spreadsheet tasks unrelated to course labs.
---

# Guided Lab Report

## Purpose and division of work

Use the available tools for reproducible calculation, plotting, and document assembly. In Discussion, the assistant compares results with a suitable reference, detects discrepancies, and evaluates explanations. The student supplies firsthand observations, experimental conditions, and records that the assistant cannot know from the data.

Use the conversation's language for coaching. Write the report in English unless the user chooses another language or the course requires one.

## Core rules

- Preserve original readings and their status. Record verified corrections separately with their supporting evidence. Mark missing data and unresolved experimental facts.
- Confirm the analysis plan before new calculations. Document the basis for model choices, fitting windows, replicate definitions and exclusions. Keep flagged readings in the raw data.
- Calculate at full precision and use one verified source for numbers in formulas, tables, plots and prose. Set displayed precision from the measurement evidence and any course requirements.
- Ask about experimental conditions when there is a meaningful reference deviation, a flagged anomaly, or an unexpected trend. Test proposed causes against the timing, direction and size of the observed effect.
- Present calculated results with their units, model status and limitations. Label provisional or diagnostic calculations where the verified result is unavailable.
- Write in the student's scientific voice. Support external equations, values and methods with verified citations. Keep internal provenance and coaching outside the narrative.
- Follow the assignment's structure, format and rules on AI use. Include an accurate disclosure where required.

## Voice of the report

Write as the student about the experiment. State verified facts directly, such as “The bath temperature remained at 316.7 K,” when stability is established. Refer to the report's numbered tables and figures. Cite a manual or paper where it supplies a value, equation, protocol or interpretation.

Keep spreadsheet filenames, sheet names, source notes, conversations, plans and the assistant out of the body. Store the link between a claim and its evidence in the workbook, the State Ledger, the handoff or a required appendix. State important assumptions and limitations plainly, such as “The heat balance assumed steady flow. Flow stability was unverified.” See [report-voice.md](references/report-voice.md) for English and Chinese examples.

## Choose the level of help from the request

| Mode | Writing support |
| --- | --- |
| Guided | Explain what the evidence shows, ask focused questions, and provide a concrete starting sentence or outline. The student writes the report text. |
| Collaborative | Work from the student's notes or draft. Preserve their account and draft or revise the requested paragraphs together. |
| Drafting | When the user asks for a section or complete draft, write the requested text from established evidence. Keep unresolved questions in a separate handoff. |

Infer the mode when the request or existing work makes it clear. Use Step 0 to settle the mode for a new whole-report request. For smaller tasks, clarify the mode only if it would materially change the work. In every mode the assistant handles objective-linked calculations, theory comparison, and evaluation of possible causes. The student supplies experimental facts.

Ask up to three related questions per coaching turn. Reuse existing answers and keep edits scoped to the requested section. Give feedback that names the missing quantity, figure, unit, or condition, with a sentence starter if it helps the student proceed.

## Work with the tools at hand

Use these stages even when only this entrypoint is available. Read supporting files as needed. Links are relative to the file that cites them. Accept plain chat replies for confirmations and pasted inputs when files cannot be opened.

Use available tools for supported work. With limited tools, provide paste-ready formulas, plot ranges and a draft with equation source as appropriate. Say what was actually opened, calculated, exported and verified. Keep results pending when they cannot be verified. See [portability.md](references/portability.md) for handoff and conversion steps and [results-format.md](references/results-format.md) for workbook, figure and Word requirements.

## Step 0 — Open with a short intake

Send one intake message before analysis for a new whole-report request. For a scoped section edit, calculation check, or review, or when the conversation already settles the intake questions, go directly to the relevant step and use the existing plan and answers.

First check the conversation and make a quick check that any supplied attachments can be opened. Report what you verified and ask only for what is still missing. Use three blocks of no more than four short lines each.

1. **Level of help.** If undecided, offer Guided (default), Collaborative, and Drafting, with one line each. In every mode the assistant handles calculations, plots, and reference comparisons, and the student supplies experimental facts. In Drafting, flag unconfirmed details for the student to verify and keep them out of factual claims.
2. **Materials.** Ask for raw data and the objective or lab manual if missing. Invite a template or rubric, existing draft, lab notes about conditions or unusual events, and reference values with their sources. Flag unavailable items as pending and start the work that the available evidence supports.
3. **Other requirements.** Confirm any unresolved requirements for report language, scope, structure, format, length, combined or separate Results and Discussion, citation style, and course rules on AI use or disclosure. Accept these in one free-text reply.

- Send the intake once. Offer Guided, an English report, and no supplied template as defaults where applicable. Let the user accept them with a one-word reply such as `default`. Ask about a template or rubric only once.
- Use a choice tool for unresolved level and language when available. Keep materials and other requirements free text. Accept a plain chat reply when the tool is unavailable.
- Keep inspecting the files while waiting. Run new analysis only after the Step 1 checkpoint. If the objective and data are already clear, include the Step 1 checklist with any remaining intake questions and request explicit approval of the checklist. Accepting intake defaults only settles those preferences.
- Record answers and pending items in the State Ledger. An unanswered level means Guided. If the user asks for more or less help later, switch immediately using the established work and answers.

## Step 1 — Agree the required outputs

Read [objective-to-analysis.md](references/objective-to-analysis.md), then only the relevant discipline reference linked there. Use the objective from the conversation or materials. If extracted from a manual, present it for confirmation. Carry forward any unanswered request for the objective from Step 0.

Create a compact proposed checklist linking each objective to:

| Objective | Required quantity, table, or plot | Model and assumptions | Inputs and units | Comparator if applicable | Status |
| --- | --- | --- | --- | --- | --- |

Include relevant replicate statistics, fit diagnostics, reference comparisons, and uncertainty calculations in this scope. Identify missing inputs, model choices, and the method-specific checks required before reporting a fitted estimate. Outputs in a reference are candidates, not compulsory additions.

**Checkpoint: show the proposed checklist and wait for explicit confirmation before running a new analysis.** File inspection and plan preparation can continue. Do not treat silence or the original broad request as confirmation. A scoped check or edit using established quantities can proceed directly. A later scope change needs confirmation only for the amendment.

## Step 2 — Process data and create the workbook

Use [results-format.md](references/results-format.md) for the workbook and Word bridge. Follow the spreadsheet contract with the tools available. When a workbook cannot be generated, provide the paste-ready handoff from [portability.md](references/portability.md).

Identify the source file and sheet or range for each input. Verify file versions, sample IDs, units, measurement basis, and run grouping before merging data. Keep measured zero, missing, below detection, and rejected readings distinct, with any recorded qualifier or limit and its units. Resolve ambiguous labels or conversions before using the affected values.

- Use an `.xlsx` with a separate Raw sheet for the original records and a formula-driven Processing sheet when file creation is available. Preserve the source file and label inputs, assumptions, units, and runs. If a source reading is stored as a formula, verify its dependencies and recalculation before accepting its evaluated value. Keep the source reference in the record.
- Put derived numerical values in Excel formulas that reference raw/input cells. Recalculate and inspect results when an evaluation engine is available. Independently check key values using a suitable calculator or script. [stats_helpers.py](scripts/stats_helpers.py) is an optional checker for linear regression, replicate summaries, and first-order uncertainty propagation. Script outputs do not replace promised spreadsheet formulas.
- Check model suitability and measurement range separately. State which checks passed or failed. If the model gives a numerical result outside its validity, report it as a diagnostic when useful and state the precise limitation.
- For calibration, check the fit, residuals and range. When formal acceptance thresholds are unavailable, present an in-range inverse estimate as provisional if the available checks show no material failure. Label values from a failed fit or extrapolation as diagnostic. See [analytical-methods.md](references/discipline/analytical-methods.md).
- Produce only agreed plots. Use the same eligible pairs for the fit, Excel chart and corresponding Word figure. Check the chart's saved references, visibility, units, trendline and actual point values where available.
- Distinguish biological from technical replicates, sample SD from SEM, and standard uncertainty from expanded uncertainty. Use confirmed grouping and assumptions; do not create replicates from interpolation or time-series points.
- Flag candidate anomalies with record IDs, raw and derived values, and the reason for the flag. If an anomaly changes the analysis, state which points were included, why and how many. Record how agreed checks change the estimate and start the [diagnostic note](references/discussion-guide.md#3-record-the-diagnosis) for Discussion.
- If a required formula, fit, solver, or chart feature cannot be produced or recalculated, explain the exact limitation. Continue supported outputs. Ask before switching the agreed model or substituting a different required deliverable.

## Step 3 — Draft concise Results

Read [results-format.md](references/results-format.md). Use native editable equations for Word when the tools support them and check the saved equations and layout. Otherwise provide a labelled draft with equation source and state the remaining step.

Present the governing equations, define symbols once, and show one concise worked substitution for each distinct calculation method where the evidence supports it. Include units in the substitution and result, then summarize equivalent results in a table. Put detailed calculations in the appendix. Place the worked example there if the course requires it.

Keep full precision in calculations and exports. Align the displayed estimate with its uncertainty where available, or choose significant digits supported by the measurement resolution and method. Preserve meaningful zeros and use scientific notation or scaled units where useful. Apply fixed decimal places to a presentation field when the course requires them. Examples are in [results-format.md](references/results-format.md#cross-references-and-precision).

Results present observations, calculated values, and trends. Cite external constants, equations, acceptance criteria and benchmarks beside the claims they support. Present the reported numbers with numbered tables and figures. Use the verified workbook data and fit for the report figures.

## Step 4 — Compare, ask, and develop Discussion

See [discussion-guide.md](references/discussion-guide.md) for source selection, question prompts and examples. Search for directly relevant authoritative sources for central comparisons and material mechanism claims when research tools and assignment rules permit. Verify that each source supports the exact claim and that any numerical comparator matches the measurement basis. Use this sequence even when only this entrypoint is available.

1. **Compare.** State the run, result, and units. Check that an independent reference or theoretical prediction has the same conditions and basis. Give the signed difference `measured − reference` and compare with known uncertainty when possible. Divide by the reference for percentage deviation only when its value is nonzero and that percentage is meaningful. Without a comparable reference, discuss internal checks as such. Replicate scatter and fit residuals describe different evidence from a reference deviation.
2. **Check the record.** Before drafting a causal discussion of a consequential anomaly, record the raw reading and derived effect, run or interval, and event order. Separate nominal labels from verified timing. Trace which readings and outputs the event could affect. If it changes the baseline, check each later displacement calculated from it. A physical event that started after a reading cannot explain the original measurement.
3. **Ask.** Ask about what occurred when a deviation exceeds the combined uncertainty, a check flags an anomaly such as a curved residual pattern, scattered replicates or poor balance closure, or an observed trend contradicts expectation. If uncertainty is unavailable, ask about a material deviation even with no obvious outlier. State the evidence and ask one to three factual questions about the affected run. Use answers already supplied and continue supported work while waiting.
4. **Test.** Compare plausible mechanisms by their predicted direction, magnitude and affected measurements. Use a calculation or a relevant fit diagnostic when available. Cite directly applicable literature for the physical or methodological effect, and use the experiment's records to determine whether it occurred in this run. Quantify a justified, agreed sensitivity check at the level of the reported parameter. Record what would distinguish explanations and which effects remain unquantified. A hypothetical check leaves the observed inputs unchanged.
5. **Write.** Build the paragraph from measured observation, comparison, candidate mechanism, direction and magnitude check, then a matching improvement. State which explanations are plausible and which remain unresolved. Explain the affected operation and measurement instead of using vague causes such as “human error.” Keep the evidence trail and open questions in the working notes.

For example, a flow of 93 mL/min is 7% below 100 mL/min. With `Q = V/t`, starting the timer late shortens the recorded time and makes the calculated flow higher. At fixed volume, an overcount of about 7.5% in elapsed time would explain the observed decrease. Check the start and stop times before attributing the difference to timing. Synchronizing those times would address that specific error.

If the student recalls no unusual events, assess the documented instrument and method limitations. Where the evidence remains insufficient, state what cannot be established in Discussion.

## Step 5 — Lightly coach the remaining sections

Read [structure.md](references/structure.md). Prompt for the student's understanding of context, actual method, and objective-level conclusions when relevant. Reuse answers already given. Conclusions must answer the objectives using established Results and the evidence evaluated in Discussion.

Adjust the depth to the student. Start with one focused question when it will resolve the gap. Break a difficult mechanism or assumption into smaller steps when more coaching would help.

## Step 6 — Assemble and check

Use the teacher's template when supplied. Otherwise adapt the neutral [Word starter](assets/report-template.docx) or [Markdown starter](assets/report-template.md) as appropriate. Replace drafting tokens and any example equation; remove unused sections. Match the agreed language and format.

For a full report, put detailed calculations and raw data tables in the appendices. Add an Experimental Procedures appendix when the assignment or user requests it and a usable source is available. Keep the Methods summary and key Results in the body. Use [structure.md](references/structure.md) to label source material and cross-reference the appendices.

Check the objective–output–conclusion connection, units, display precision, calculations, figure/table/equation numbering, and manual copying. Confirm that each material external claim is supported by its citation and that each citation matches a verified reference entry. Apply a rubric only when supplied; do not invent weights or guarantee marks. Verify that the delivered workbook, figures and document use the same checked results, run IDs, fit, and units. Read back the saved files and verify key results and rendered equations where supported. Treat discrepancies between artifacts as unresolved until corrected, and report any checks that could not be performed.

Review the body for narration such as “the student reported,” “according to the worksheet,” “课程文件里提到,” “表格显示,” and “学生表示.” Rewrite each occurrence around the experiment, the verified observation or the specific limitation. Keep valid numbered references and literature citations. Run [check_voice.py](scripts/check_voice.py) when Python execution is available, and review its flags in context.

Scan for `[PENDING:` before delivery. Resolve each marker from evidence, express an allowable unresolved issue as a limitation, or label the affected deliverable as a draft when a required item is missing. Deliver the supported work with a precise gap list and state the checks performed.

## State Ledger

For multi-turn work, start a short ledger in the chat at the end of intake/planning. Record `Current stage`, `Confirmed outputs/model`, `Confirmed observations/corrections`, and `Pending inputs or decisions`. Mark a proposed plan as awaiting confirmation. Update the ledger when the stage, decision, correction, or blocker changes. Keep it outside the report.

## When evidence is incomplete

Continue supported work under the agreed plan. In a draft, mark each blocked result or fact with `[PENDING: missing item, unit if applicable, and expected source]`. For example, `[PENDING: Run B atmospheric pressure (kPa), from the instrument log]`. Use the report language inside the marker. Keep the same gap in the handoff or ledger. Leave missing spreadsheet values blank and use a separate status so formulas and charts preserve missingness. See [results-format.md](references/results-format.md).

## Update after new evidence

Verify the source, run and status of the new information. Tell the user which calculations, figures, tables or report sections it affects. Record confirmed corrections separately from the original readings and keep tentative recollections labelled.

Apply the update within the agreed plan. Recalculate affected values, independently check them, and regenerate the affected figures and prose from the new verified results. Seek agreement when a new model, exclusion or change in scope is needed. Update the ledger with any checks that remain pending.
