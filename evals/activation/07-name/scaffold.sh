#!/usr/bin/env bash
# Writes this case's synthetic fixture into the run's empty workspace (spec 004).
set -euo pipefail
mkdir -p "$(dirname 'docs/prospects/plot-share/dossier.md')"
cat > 'docs/prospects/plot-share/dossier.md' <<'FIXTURE_EOF'
---
prospect: plot-share
title: Plot sharing for community gardens
status: decided
decision: go
goal: side project
created: 2026-11-02
last_scouted: 2026-11-10
recheck:
---

<!-- Synthetic fixture for coaster's activation test (spec 004). The idea, the people and the evidence are invented for the test. -->

# Plot sharing for community gardens

## At a glance

| Lens | Reading |
|---|---|
| Timely | Waitlists are long now (E-01). |
| Open | Matching is done by word of mouth (F-01). |
| Wanted | Both sides say they would share (F-02, F-03). |
| Monetizable | Not looked at. |
| Feasible | A small web app; the hard part is trust between strangers. |
| Adoptable | Spreads garden by garden through coordinators. |

**Leading shape:** a matching board each garden's coordinator runs.

**First risks to retire:** trust between strangers sharing a plot.

**Owed by the user:** whether income matters.

**Suggested call (a suggestion, not the decision):** go, for one garden.

**Evidence opened:** _0 of 3 lane entries `grounded`; all field or reported._

**Freshness:** scouted 2026-11-10.

## Intent

### The hunch

Community gardens have long waitlists, while some plot holders can't keep up
with a whole plot. An app could match them with neighbours who want to share a
plot and the work.

### Who has the problem

People on a community-garden waitlist, and plot holders who have too little
time for a full plot.

### What I want out of it

A small side project I could run for my own town first.

### Constraints I already know

Evenings and weekends only. No budget for paid marketing.

### Anything close that I know of

Garden notice boards and neighbourhood chat groups.

### Unstated

- Whether income matters.

## Evidence

**Link check:** _not run yet._

### Reported at capture

- **E-01** [reported] The user's local garden has a waitlist of about two years. 2026-11-02.
- **E-02** [reported] The user knows two plot holders who gave up their plots for lack of time. 2026-11-02.

### Field notes

- **F-01** [field] A garden coordinator said shared plots are allowed but arranged by word of mouth. 2026-11-09.
- **F-02** [field] A plot holder said she would share half her plot with someone reliable. 2026-11-09.
- **F-03** [field] Two people on the waitlist said they would take half a plot now rather than wait. 2026-11-10.

## Readings

### Timely

Waitlists are long now (E-01).

### Open

Matching happens by word of mouth (F-01).

### Wanted

Both sides say they would share (F-02, F-03).

### Feasible

A small web app; trust between strangers is the hard part.

### Adoptable

Through each garden's coordinator.

### Not looked at

Monetizable.

## Shape options

## Risks worth retiring

| ID | Risk | Why it matters | Cheapest test | Urgency | From | Disposition |
|---|---|---|---|---|---|---|

## Decisions

- 2026-11-20: **go**, for one garden first. The user's decision.

## Hand-offs
FIXTURE_EOF
test -s 'docs/prospects/plot-share/dossier.md'
