# SN CREATOR OS — Deployment Gate v3.0

## Included
- Docker image definition
- Compose deployment definition
- Restart policy
- Read-only container filesystem
- no-new-privileges security option
- Temporary filesystem for /tmp
- Environment template
- Docker ignore rules

## Before production
1. Build and scan the image.
2. Supply secrets through a real secret manager.
3. Put HTTPS/reverse proxy in front.
4. Configure production database and backups.
5. Configure monitoring/logging.
6. Run browser automation against the deployed URL.
7. Run external load/security checks.
8. Perform rollback drill.

This package is deployment-ready configuration, not proof of a production deployment.
