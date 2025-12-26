#!/bin/bash
set -e

# Генерируем env.js с двумя хостами
cat > env.js << EOF
window.__CONFIG__ = {
  API_HOST: "${API_HOST:-http://localhost:8000}",
  PUBLIC_HOST: "${PUBLIC_HOST:-http://localhost:8000}"
};
EOF

exec "$@"

