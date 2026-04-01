#!/bin/bash
set -euo pipefail

ENV=${1:?Usage: ./apply.sh <environment>}
ENV_PATH="terraform/environments/$ENV"

echo "Applying Terraform for environment: $ENV"

# Validate environment exists
if [ ! -d "$ENV_PATH" ]; then
  echo "Error: Environment '$ENV' does not exist at $ENV_PATH"
  exit 1
fi

# Check Terraform is installed
if ! command -v terraform >/dev/null 2>&1; then
  echo "Error: Terraform is not installed"
  exit 1
fi

# Initialize Terraform
terraform -chdir="$ENV_PATH" init -input=false

# Validate configuration
terraform -chdir="$ENV_PATH" validate

echo ""
echo "========== Terraform Apply =========="

# Apply saved plan if exists (preferred for CI)
if [ -f "$ENV_PATH/tfplan" ]; then
  echo "Applying previously generated plan (tfplan)..."
  terraform -chdir="$ENV_PATH" apply -input=false tfplan
else
  echo "No saved plan found. Applying directly..."
  terraform -chdir="$ENV_PATH" apply -auto-approve -input=false
fi

echo "===================================="
echo ""

echo "Apply completed successfully for $ENV"