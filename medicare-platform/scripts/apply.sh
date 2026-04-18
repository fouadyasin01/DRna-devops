#!/bin/bash
set -euo pipefail

ENV=${1:?Usage: ./apply.sh <environment>}

ROOT_PATH="terraform/root"
TFVARS_PATH="terraform/environments/$ENV/terraform.tfvars"
STATE_PATH="../environments/$ENV/terraform.tfstate"
PLAN_FILE="tfplan-$ENV"

echo "Applying Terraform for environment: $ENV"

# Validate tfvars
if [ ! -f "$TFVARS_PATH" ]; then
  echo "Error: tfvars not found for '$ENV'"
  exit 1
fi

# Init with correct backend (CRITICAL)
terraform -chdir="$ROOT_PATH" init \
  -reconfigure \
  -backend-config="path=$STATE_PATH" \
  -input=false

# Validate
terraform -chdir="$ROOT_PATH" validate

# Apply (uses saved plan if exists)
if [ -f "$ROOT_PATH/$PLAN_FILE" ]; then
  terraform -chdir="$ROOT_PATH" apply "$PLAN_FILE"
else
  terraform -chdir="$ROOT_PATH" apply \
    -var-file="../environments/$ENV/terraform.tfvars" \
    -auto-approve \
    -input=false
fi

echo ""
echo "Apply completed for $ENV"