# SN CREATOR OS — Production Deployment Checklist

## Phase 1 — Package
- [ ] Upload/extract `snm_creator_os_v4.37.zip`
- [ ] Confirm `server.py` and `Dockerfile` are present
- [ ] Preserve the locked `server.py` SHA-256

## Phase 2 — Build
- [ ] Build Docker image from the package
- [ ] Confirm image build exits successfully
- [ ] Record image tag/digest

## Phase 3 — Run
- [ ] Start container with the platform-provided `PORT`
- [ ] Do not hard-code a production port
- [ ] Confirm the process remains running

## Phase 4 — Health
- [ ] `GET /health` returns HTTP 200
- [ ] `GET /ready` returns HTTP 200
- [ ] `GET /` returns HTTP 200
- [ ] Unknown route returns HTTP 404

## Phase 5 — External
- [ ] Open the platform-generated public URL
- [ ] Repeat `/health` externally
- [ ] Confirm logs show no startup exception
- [ ] Confirm restart/redeploy succeeds

## Phase 6 — Lock
- [ ] Record deployment URL
- [ ] Record image digest
- [ ] Record deployment timestamp
- [ ] Mark production runtime PASS only after the external checks pass

## Rules
- Do not change routing during deployment verification.
- Do not add dependencies unless an actual import requires them.
- Do not claim Docker/runtime PASS without real Docker/runtime evidence.
