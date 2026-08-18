# SN CREATOR OS — Deployment Contract

## Locked application contract
- [x] `server.py` is the application entrypoint
- [x] `PORT` environment variable is supported
- [x] Default application port is `8000`
- [x] HTTP routes verified in-process: `/health`, `/ready`, `/`, unknown-route 404
- [x] `ThreadingHTTPServer` + `serve_forever()` verified in-process
- [x] No third-party Python dependencies identified

## Container contract
- [x] Dockerfile exists
- [x] Python 3.12 slim base is specified
- [x] `/app` workdir is specified
- [x] Container exposes port 8000
- [x] Container starts `server.py`
- [ ] Docker image build/run: must be verified on a host with Docker access
- [ ] External deployment health check: must be verified after deployment

## Runtime rule
Do not change application routing or the locked HTTP contract while performing deployment tests.

## Verification limitation
The current execution environment does not provide usable Docker access and later Python subprocess checks hung. Therefore Docker build/runtime PASS is intentionally NOT claimed.
