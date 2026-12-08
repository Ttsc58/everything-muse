# Point Claude Code at Meta Model API (Anthropic Messages surface).
# Dot-source it, then run `claude`:   . .\claude-code.env.ps1
# Requires $env:MODEL_API_KEY. Pin EVERY model alias to a Muse model.
$env:ANTHROPIC_BASE_URL             = "https://api.meta.ai"        # no /v1
$env:ANTHROPIC_AUTH_TOKEN           = $env:MODEL_API_KEY           # bearer, not ANTHROPIC_API_KEY
$env:ANTHROPIC_MODEL                = "muse-wonder-1.0"
$env:ANTHROPIC_DEFAULT_OPUS_MODEL   = "muse-wonder-1.0"
$env:ANTHROPIC_DEFAULT_SONNET_MODEL = "muse-spark-1.3"
$env:ANTHROPIC_DEFAULT_HAIKU_MODEL  = "muse-ember-1.0"
$env:CLAUDE_CODE_SUBAGENT_MODEL     = "muse-ember-1.0"
$env:ENABLE_TOOL_SEARCH             = "true"
