# Portwyrm acceptance evidence

The [Portwyrm Acceptance workflow](https://github.com/groupsum/wyrmctl/actions/workflows/live-npm-gate.yml) runs `packages/wyrmctl/tests/e2e` against the digest pinned in `deploy/portwyrm/compose.ci.yml`.

Status: passed

Verification command:

- `NPMCTL_REAL_NPM=1 NPM_BASE_URL=http://127.0.0.1:<port>/api NPM_IDENTITY=admin@example.test NPM_SECRET=wyrmctl-test-password uv run pytest --no-cov -m npm packages/wyrmctl/tests/e2e`

Result:

- `7 passed`
