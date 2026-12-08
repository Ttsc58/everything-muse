# Responses API call from PowerShell. Requires $env:MODEL_API_KEY.
$body = @{
  model     = "muse-wonder-1.0"
  reasoning = @{ effort = "high" }
  input     = "Plan the upgrade of a Flask app from SQLAlchemy 1.4 to 2.0: list breaking changes and the order to fix them."
} | ConvertTo-Json -Depth 5

Invoke-RestMethod -Method Post -Uri "https://api.meta.ai/v1/responses" `
  -Headers @{ Authorization = "Bearer $env:MODEL_API_KEY" } `
  -ContentType "application/json" -Body $body |
  Select-Object -ExpandProperty output
