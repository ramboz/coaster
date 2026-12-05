#!/usr/bin/env bash
# Writes this case's synthetic fixture into the run's empty workspace (spec 004).
set -euo pipefail
mkdir -p "$(dirname 'docs/prospects/plot-share/dossier.md')"
cat > 'docs/prospects/plot-share/dossier.md' <<'FIXTURE_EOF'
---
prospect: plot-share
title: Plot sharing for community gardens
status: hunch
decision: pending
goal: side project
created: 2026-11-02
last_scouted: 
recheck:
---

<!-- Synthetic fixture for coaster's activation test (spec 004). The idea, the people and the evidence are invented for the test. -->

# Plot sharing for community gardens

## At a glance

_Not framed yet._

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

## Readings


## Shape options

## Risks worth retiring

| ID | Risk | Why it matters | Cheapest test | Urgency | From | Disposition |
|---|---|---|---|---|---|---|

## Decisions


## Hand-offs
FIXTURE_EOF
test -s 'docs/prospects/plot-share/dossier.md'
