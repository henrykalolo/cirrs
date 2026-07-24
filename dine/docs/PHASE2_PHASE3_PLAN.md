# Phase 2 & Phase 3 Plan — CIRRS

Phase 2 (Core integrations & matching improvements):

1. DSP Integrations
   - Implement per-DSP parser modules (Spotify, YouTube, Apple Music) with field mappings.
   - Add SFTP ingestion profiles and scheduled pollers (already scaffolded `poll_sftp` management command).

2. WIPOCOS Integration
   - Implement authenticated lookup endpoints in `wipocos_client` and wire into matching service.
   - Add batching lookup to reduce round-trips.

3. Enhanced Matching
   - Add configurable fuzzy-match thresholds per source.
   - Build a reconciliation UI to review low-confidence matches.

4. MRA & Broadcasting
   - Finalize MRA API contract and BML calculation module.
   - Add broadcaster upload validation and reporting.

5. Claims Management
   - Build claims API & admin views (done). Implement email notifications and manual claim resolution workflow.

6. Audit & Financial Integrity
   - Implement signed audit log exports and immutable S3 object storage with retention policies.

Phase 3 (Portals, Distribution & Transparency):

1. Member Portal
   - React/TS portal with JWT auth, earnings dashboard, and registration flows.
   - Implement paginated statements and export (CSV/PDF).

2. Public Dashboard
   - Aggregated metrics, methodology pages, and downloadable transparency reports.

3. Distribution Engine
   - Integrate normalized plays into WIPOCOS distribution engine and log distributions in DINE.
   - Implement simulated dry-run calculations for stakeholder review.

4. CI/CD and Infra
   - Harden Docker images, add GitHub Actions, and Kubernetes manifests for staging/production.

Milestones & Deliverables:
- M2.1: DSP parsers + daily SFTP ingest
- M2.2: WIPOCOS lookup + 80% auto-match accuracy on test set
- M3.1: Member portal MVP
- M3.2: Public transparency dashboard + initial distributions
