#!/bin/bash
set -euo pipefail

ENV=${1:-dev}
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

# Apply saved plan if exists
if [ -f "$ENV_PATH/tfplan" ]; then
  echo "Applying saved plan"
  terraform -chdir="$ENV_PATH" apply -input=false tfplan
else
  echo "No saved plan found, applying directly"
  terraform -chdir="$ENV_PATH" apply -auto-approve -input=false
fi

echo "Apply completed successfully for $ENV"