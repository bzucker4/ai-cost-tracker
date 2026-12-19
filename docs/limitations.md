# Limitations

- Cost figures are estimates based on public list prices only.
- Actual invoices may differ significantly under negotiated rates or subscriptions.
- The Action does not call any external billing APIs.
- Token extraction from arbitrary log formats is best-effort; prefer explicit inputs or a well-formed token file when possible.
- PR comment posting requires the workflow to have `pull-requests: write` permission and a valid `GITHUB_TOKEN`.
- Only a limited set of models have first-class pricing entries; others use fallback rates.
