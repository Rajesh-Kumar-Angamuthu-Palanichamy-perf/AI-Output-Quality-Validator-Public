from aoqv.governance.exceptions import GovernanceException

try:
    raise GovernanceException(
        "Governance validation failed."
    )

except GovernanceException as error:
    print("Exception caught successfully:")
    print(error)