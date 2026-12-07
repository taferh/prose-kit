# Brief: Test your knowledge graph like you test code

<!-- EXAMPLE PIECE shipped with the kit. Section 03 contains planted defects
     so you can watch the checks fail. Fix them as a first exercise. -->

## Reader
CTO at a mid-sized life-science company that runs a knowledge graph behind its research search and AI tools. Knows what RDF is and has heard of SHACL; their team does not run validation in the pipeline. Sees this in their LinkedIn feed.

## Business problem
Scientists quietly stop trusting the platform because data breaks without anyone noticing, so an expensive platform loses its users and its budget.

## Outcome
The reader has their team add a SHACL validation step to the graph pipeline this sprint, and books a call with Semantic Partners to pick the first shapes.

## Main claim
Knowledge graphs fail silently, so they need tests that fail loudly, and SHACL shapes run in CI are those tests.

## Takeaways
1. Graph breakage is silent by default.
2. Shapes are unit tests for data and belong in version control with the mappings.
3. Start with three shapes in warning mode, then make them blocking.

## Proof
- The renamed-field scenario (hypothetical, for this example piece only).
- clearance: anonymised (no approval needed)

## Call to action
Book a 30-minute call to pick the first three shapes for your graph (example offer: replace with Semantic Partners' real one). [link]

## Non-goals
- A SHACL syntax tutorial
- Comparing validators or triple stores
- Ontology design

## Constraints
length_words: 520
register: expert peer, plain, no marketing tone
format: blog post
channel: Semantic Partners blog, cross-posted to LinkedIn

## Sources
- The renamed-field scenario is a hypothetical illustration, not a client story.
- SHACL Recommendation (W3C): severity levels sh:Violation, sh:Warning and sh:Info.
- pySHACL: command-line SHACL validator.
