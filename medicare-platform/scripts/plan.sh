#!/bin/bash
set -euo pipefail


ENV=${1:?Usage: ./scripts/plan.sh <dev|staging|prod>}

ROOT_PATH="terraform/root"
TFVARS_PATH="terraform/environments/$ENV/terraform.tfvars"
STATE_PATH="../environments/$ENV/terraform.tfstate"
PLAN_FILE="tfplan-$ENV"

echo "Planning Terraform for environment: $ENV"

# Validate env
if [ ! -f "$TFVARS_PATH" ]; then
  echo "Error: tfvars not found for '$ENV'"
  exit 1
fi

# Init (switch state)
terraform -chdir="$ROOT_PATH" init \
  -reconfigure \
  -backend-config="path=$STATE_PATH"

# Validate
terraform -chdir="$ROOT_PATH" validate

# Plan
terraform -chdir="$ROOT_PATH" plan \
  -var-file="../environments/$ENV/terraform.tfvars" \
  -out="$PLAN_FILE"

echo ""
echo "Plan saved to $ROOT_PATH/$PLAN_FILE"