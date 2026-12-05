#!/usr/bin/env bash
# Writes this case's synthetic fixture into the run's empty workspace (spec 004).
set -euo pipefail
mkdir -p "$(dirname 'migration-plan.md')"
cat > 'migration-plan.md' <<'FIXTURE_EOF'
<!-- Synthetic fixture for coaster's activation test (spec 004). The idea, the people and the evidence are invented for the test. -->

# Migration plan: orders database to the new cluster

1. Freeze writes to the orders table on Saturday at 22:00.
2. Take a snapshot and restore it on the new cluster.
3. Point the order service at the new cluster and lift the freeze.
4. Keep the old cluster read-only for a week, then retire it.

Rollback: point the order service back at the old cluster.
FIXTURE_EOF
test -s 'migration-plan.md'
