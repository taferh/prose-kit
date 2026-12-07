# Outline

status: frozen

## 01-silent-failure
claim: Knowledge graphs break silently, so they need tests that fail loudly.
evidence: Hypothetical renamed upstream field that strips identifiers while the load still succeeds.
words: 110

## 02-shapes-are-tests
claim: SHACL shapes are unit tests for data and belong in version control next to the mappings.
evidence: Example shapes (one InChIKey per compound); validation report contents; pySHACL runs from the command line.
words: 150

## 03-pipeline
claim: Adding validation to CI takes one job, and severity levels let you roll it out gradually.
evidence: Scratch-graph job design; SHACL severity levels from the Recommendation.
words: 160

## 04-first-three-shapes
claim: Write three shapes for your costliest past failures this sprint, in warning mode first.
evidence: Callback to the renamed-field scenario from section 01.
words: 100
