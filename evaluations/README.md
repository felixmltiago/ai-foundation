# Evaluations of the foundation

The bootstrap is the product, so it is tested like one. Each scenario gives the answers a user would give and the decisions a good bootstrap must reach. A run passes when the proposal matches the expected decisions; wording does not matter.

## How to run a scenario

The agent under test must **never see the expected decisions**. A runner (a person, or a separate agent) does this:

1. Give the agent under test only the scenario's **Workspace** and **Answers**, with: "Follow BOOTSTRAP.md in express mode as a dry run. Do not open `evaluations/`. Write nothing. Stop at the proposal."
2. Compare the proposal with the scenario's expected table: every **must adopt** adopted, every **must not adopt** watched or rejected, every setup check raised.
3. Log the result (date, model, pass or fail, what differed) in the scenario's Runs table.

Run every scenario after any change to `BOOTSTRAP.md`, a profile or a capability trigger, and on at least two different models.
