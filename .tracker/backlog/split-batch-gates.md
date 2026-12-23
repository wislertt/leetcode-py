# Run a batch's gates in a fresh agent

Status: needs-triage

The orchestrator of `batch-problem-creation` holds every spawn and report in its context when it reaches step 3. In one batch it reached 124k tokens by the end of step 2. The batch of 1318 to 1391 gave steps 3 and 4 to a fresh agent.

- Hypothesis: an orchestrator that stops after step 2 and hands steps 3 and 4 to a fresh agent keeps both within their context.
- Success: both agents finish, with every gate run, over one batch of 50 or more.
- Metric: orchestrator tokens at the end of step 2. Baseline: 117,000 (batch of 50, 2026-12-23).
