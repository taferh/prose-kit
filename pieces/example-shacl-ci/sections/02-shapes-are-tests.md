## Shapes are unit tests for data

SHACL shapes do for a graph what unit tests do for code. They state what correct looks like, in a form a machine can check. A shape can require that every compound has exactly one InChIKey, or that every assay result links to a target.

Validation runs the shapes against the graph and returns a report. The report lists each node that breaks a rule, the rule it broke, and the offending value. That is what a failing test gives a developer: what broke, where, and why.

The analogy goes further. Shapes are files, so they belong in version control next to the mappings that produce the data. They change in pull requests, so a reviewer sees the rule and the data change together. A validator such as pySHACL runs from the command line, so it fits into any pipeline that can run a script.
