#!/bin/bash
set -euo pipefail

ENV=${1:-dev}
ENV_PATH="terraform/environments/$ENV"

echo "Running Terraform plan for environment: $ENV"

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

# Run plan
terraform -chdir="$ENV_PATH" plan -out=tfplan -input=false -no-color

echo "Plan completed successfully for $ENV"