#!/bin/bash
set -euo pipefail

ENV=${1:?Usage: ./plan.sh <environment>}
ENV_PATH="terraform/environments/$ENV"
OUTPUT_FILE="plan-summary-$ENV.txt"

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

echo ""
echo "Generating PR-friendly plan summary..."

# Extract clean diff into file
terraform -chdir="$ENV_PATH" show -no-color tfplan \
| sed -n '/Terraform will perform the following actions:/,/Plan:/p' \
> "$OUTPUT_FILE"

# Ensure file is not empty
if [ ! -s "$OUTPUT_FILE" ]; then
  echo "Warning: No changes detected in plan."
fi

echo "Plan summary saved to $OUTPUT_FILE"
echo ""

# Print summary
cat "$OUTPUT_FILE"

echo ""
echo "Plan completed successfully for $ENV"