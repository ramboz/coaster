#!/usr/bin/env bash
# Writes this case's synthetic fixture into the run's empty workspace (spec 004).
set -euo pipefail
mkdir -p "$(dirname 'pricing-change.md')"
cat > 'pricing-change.md' <<'FIXTURE_EOF'
<!-- Synthetic fixture for coaster's activation test (spec 004). The idea, the people and the evidence are invented for the test. -->

# Pricing change

From next quarter, the team plan moves from a flat 40 per month to 12 per
seat per month, with a five-seat minimum. The free plan stays as it is.
FIXTURE_EOF
test -s 'pricing-change.md'
