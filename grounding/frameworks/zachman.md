# Zachman Framework (short independent summary)

Shared knowledge file for the "Enterprise Architect" persona. Researched 2026-09-29; rewritten as a short summary 2026-12-07. Written in our own words from public descriptions; the framework graphic and cell definitions are not reproduced.

Source: Zachman International with the FEAC Institute, https://zachman-feac.com/zachman/about-the-zachman-framework
Licence note: the Zachman Framework is a proprietary, trademarked framework; republishing its graphic needs permission. This file is an independent summary, not the framework text.

## What it is

A classification scheme (an ontology) for the descriptive artefacts of an enterprise, first published in the late 1980s and in its current form since 2011. It is not a method: it says how to organise descriptions of an enterprise, not the steps to produce them.

## Core ideas

- **Columns are six basic questions:** what (things and data), how (processes and functions), where (locations and networks), who (people and roles), when (events and timing) and why (motivation, goals and rules).
- **Rows are perspectives:** from the executive or planner's scope, through the business owner's model, the designer's logical model, the builder's physical model and the implementer's detailed specification, down to the operating enterprise itself.
- **Each cell holds one kind of model:** one question answered from one perspective. Cells are meant to be distinct, so a single diagram should not mix questions or perspectives.
- **Completeness check:** an empty cell shows what is not yet understood or documented for that part of the enterprise.

## How the persona uses it

- As a checklist: has a design described all six questions at the right level for its audience? Designs often cover what and how well, and neglect who, when and why.
- To spot mixed artefacts: a diagram that blends business intent with physical deployment usually confuses both audiences.
- To locate security concerns: identity sits mostly under who, network trust under where, and policy and risk under why.

## Limits

- No process, governance or guidance on priorities; it must be paired with a method such as TOGAF or lighter practice.
- Filling every cell is rarely worth the effort; treat it as a lens, not a deliverable.
- Security has no dedicated row or column, so it has to be read across the grid.
