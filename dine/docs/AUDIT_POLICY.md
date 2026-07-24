CIRRS Audit & Immutability Policy

Purpose:
- Ensure all raw usage data and transformations are immutable and fully traceable.

Guidelines:
- Raw usage files and raw rows are never deleted. Records may be marked as deprecated but remain present.
- All transformations and financial calculations are recorded in `AuditLog` with `performed_by`, `occurred_at`, and `payload` describing inputs and outputs.
- Distribution calculations must reference the exact `normalized_play` rows and the `ingestion_job` provenance used.
- Access to audit logs is read-only via admin/UI for authorized personnel. Any manual correction must create an audit entry recording the reason and the operator.
- Backups: Postgres WAL archiving + periodic snapshots. Store raw files in immutable object storage (S3 with object lock when required).

Implementation notes:
- Use `AuditLog` table for all system events, and append-only writes. Never perform updates that overwrite historical `payload`.
- Use digital signatures or checksums for files (`sha256`) recorded in `RawUsageFile`.
