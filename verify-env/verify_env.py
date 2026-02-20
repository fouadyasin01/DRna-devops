#!/usr/bin/env python3

import subprocess
from colorama import Fore, Style, init
import argparse
import json

init()

TOOLS = {
    "docker": ["docker", "--version"],
    "git": ["git", "--version"],
    "kubectl": ["kubectl", "--version"],
    "terraform": ["terraform", "version"],
    "helm": ["helm", "--version"],
    "ansible": ["ansible", "--version"]
}

def check_tools(verbose=False, json_output=False):
    results = {}
    for name, cmd in TOOLS.items():
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                results[name] = "FOUND"
            else:
                results[name] = "MISSING"
        except FileNotFoundError:
            results[name] = "MISSING"

    if json_output:
        return json.dumps(results, indent=2)
    else:
        output_lines = []
        for tool, status in results.items():
            color = Fore.GREEN if status == "FOUND" else Fore.RED
            if verbose:
                output_lines.append(color + f"Checking {tool}... result: {status}" + Style.RESET_ALL)
            else:
                output_lines.append(color + f"{tool}: {status}" + Style.RESET_ALL)
        return "\n".join(output_lines)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Tool checker")
    parser.add_argument("--verbose", action="store_true", help="Enable detailed output")
    parser.add_argument("--json-output", action="store_true", help="Output results in JSON")
    args = parser.parse_args()

    print(check_tools(verbose=args.verbose, json_output=args.json_output))

