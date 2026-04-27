#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" >/dev/null 2>&1 && pwd)"
TARGET_DIR="${SCRIPT_DIR}/FASTAPI_auth_jwt_service"
TARGET_FILE="${TARGET_DIR}/.env"

mkdir -p "$TARGET_DIR"

if [[ -f "$TARGET_FILE" ]]; then
  read -r -p "${TARGET_FILE} already exists. Overwrite? (y/N): " overwrite
  if [[ ! "$overwrite" =~ ^[Yy]$ ]]; then
    echo "Keeping existing ${TARGET_FILE}."
    exit 0
  fi
fi

default_secret() {
  if command -v openssl >/dev/null 2>&1; then
    openssl rand -hex 32
  elif command -v python3 >/dev/null 2>&1; then
    python3 - <<'PY'
import secrets
print(secrets.token_hex(32))
PY
  else
    echo ""
  fi
}

generated_secret="$(default_secret)"

if [[ -n "$generated_secret" ]]; then
  echo "Generated a default secret key for you."
  read -r -p "JWT secret key [press Enter to use generated]: " input_secret
  secret_key="${input_secret:-$generated_secret}"
else
  read -r -p "JWT secret key: " secret_key
fi

if [[ -z "$secret_key" ]]; then
  echo "Error: JWT secret key cannot be empty."
  exit 1
fi

read -r -p "JWT algorithm [HS256]: " input_algorithm
algorithm="${input_algorithm:-HS256}"

while true; do
  read -r -p "Access token expiry minutes [30]: " input_expiry
  expiry_minutes="${input_expiry:-30}"
  if [[ "$expiry_minutes" =~ ^[0-9]+$ ]] && [[ "$expiry_minutes" -gt 0 ]]; then
    break
  fi
  echo "Please enter a positive integer (example: 30)."
done

cat > "$TARGET_FILE" <<EOF
JWT_SECRET_KEY="$secret_key"
JWT_ALGORITHM="$algorithm"
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=$expiry_minutes
EOF

chmod 600 "$TARGET_FILE" || true

echo "Created ${TARGET_FILE} successfully."
