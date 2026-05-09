import argparse
import logging


PROTECTED_NAMESPACES = [
    "kube-system",
    "monitoring",
    "argocd"
]


logging.basicConfig(
    filename="runbook_audit.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)


def main():

    parser = argparse.ArgumentParser(
        description="CrashLoopBackOff remediation runbook"
    )

    parser.add_argument(
        "--namespace",
        required=True
    )

    parser.add_argument(
        "--pod",
        required=True
    )

    parser.add_argument(
        "--dry-run",
        action="store_true"
    )

    args = parser.parse_args()

    print("=" * 60)
    print("RUNBOOK EXECUTED")
    print("=" * 60)

    print(f"Namespace: {args.namespace}")
    print(f"Pod: {args.pod}")

    #
    # Guardrail:
    # Protected namespaces
    #

    if args.namespace in PROTECTED_NAMESPACES:

        print(
            f"Blocked remediation for protected namespace: "
            f"{args.namespace}"
        )

        logging.warning(
            f"Blocked protected namespace={args.namespace}"
        )

        return

    #
    # Dry-run mode
    #

    if args.dry_run:

        print(
            f"[DRY-RUN] Would remediate pod: {args.pod}"
        )

        logging.info(
            f"DRY-RUN remediation pod={args.pod}"
        )

        return

    #
    # Real remediation
    #

    print(
        f"Executing remediation for pod: {args.pod}"
    )

    logging.info(
        f"Remediation executed pod={args.pod}"
    )


if __name__ == "__main__":
    main()
