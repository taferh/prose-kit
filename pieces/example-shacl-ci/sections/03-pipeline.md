## Adding Validation To The Pipeline

Adding validation to CI takes one job: run the shapes after every load and fail the build on any violation. In practice this means a short job in the same CI system that already tests the mapping code. The job loads the new data into a scratch graph, runs the validator, and exits with an error if the report is not clean. It's worth noting that this integrates seamlessly with existing tooling — GitHub Actions, GitLab and Jenkins all handle it. The result is not just a quality gate, it is a very clear contract between the people who produce data and the people who use it. Start with a handful of shapes for the failures that have already hurt you.

Severity levels make the rollout gradual. SHACL lets each shape declare whether a breach is a violation, a warning or information. Begin with warnings for new rules, watch the reports for a week, and promote a rule to a violation once the data meets it.
