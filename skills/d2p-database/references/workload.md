# Transactions and query design

## Writes

Show the transaction boundary for each business action. Include the stale revision and duplicate request outcomes.
Identify competing writers and the constraint, lock or conditional update that resolves conflicts.
Define the scope of a retry key and the response to a repeated request with different input.
Test with independent connections. Verify the final records, affected quantities and side effects.

Keep remote calls outside the transaction. Release database connections before waiting for external responses.
For uncertain results, specify how to reconcile a completed operation before repeating it.

## Reads

Start with filters, permission scope, sort order, expected row counts and the unit being counted.
Use set-based reads and bulk writes. Avoid one statement per record.
Prefer one query when it preserves meaning and costs less. Compare bounded batches when joins multiply rows.
For example, two lines and three attachments can produce six joined rows for one order.
Aggregate collections separately before joining or fetch children for a page of parent IDs in one batch.

Filter and paginate in the database with a stable tie-breaker. Compare summary counts with matching IDs across pages.
Review foreign keys, joins, filters and ordering against existing indexes. Account for write costs and redundant indexes.
Inspect the plan on representative data. Use EXPLAIN ANALYZE only for authorized, bounded, read-only non-production queries.
It executes the statement. Check actual rows, loops and estimates before recommending changes.

## Performance evidence

Compare the same workload and concurrency before and after. Record end-to-end latency and each measurement separately.

| Measurement | Boundary |
| --- | --- |
| SQL statements | Count executions per operation, including repeated lookups and retries. |
| Pool acquisition time | Measure from requesting a connection until the pool supplies it. |
| Connection hold time | Measure each checkout until the connection returns to the pool. |
| Peak concurrent checkouts | Count the maximum overlapping holds within the same test window. |
| SQL execution time | Record statement durations separately from pool waits and application work. |

Run the same test with one record and a realistic batch. Assert the expected query budget where stable.
Report missing measurements as pending. A smaller query count alone cannot establish a speedup.
