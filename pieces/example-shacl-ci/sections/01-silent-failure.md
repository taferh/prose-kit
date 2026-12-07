## A broken graph fails silently

Knowledge graphs break silently, so they need tests that fail loudly. When a code change breaks an API, a test goes red within minutes. When a data load breaks a graph, nothing goes red at all.

Picture an upstream source that renames one field. Every compound from that source loses its structure identifier. The load succeeds, the graph is still valid RDF, and the search page still works. A query returns fewer rows, a dashboard looks a little thin, and a month later a scientist stops trusting the platform.

The fix is the discipline we already apply to code. Write down what correct looks like, and check it on every change.
