# Evaluations of the foundation

The bootstrap is the product, so it is tested like one. Each scenario gives the answers a user would give and the decisions a good bootstrap must reach. A run passes when the proposal matches the expected decisions; wording does not matter.

## How to run a scenario

1. Open any capable agent with this foundation readable.
2. Say: "Run BOOTSTRAP.md in express mode as a dry run. Play the scenario in `evaluations/scenarios/<file>` as the user. Stop at the proposal; write nothing."
3. Compare the proposal with the scenario's expected table: every **must adopt** adopted, every **must not adopt** watched or rejected, the setup checks raised.
4. Log the result (date, model, pass or fail, what differed) at the end of the scenario file.

Run every scenario after any change to `BOOTSTRAP.md`, a profile or a capability trigger, and on at least two different models.
