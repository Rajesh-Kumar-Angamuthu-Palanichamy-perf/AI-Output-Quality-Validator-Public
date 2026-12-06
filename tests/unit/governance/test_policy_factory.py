from aoqv.governance.policy_factory import GovernancePolicyFactory


def test_hallucination_policy_from_config():

    policy = GovernancePolicyFactory.create(
        "hallucination"
    )

    assert policy.name == "hallucination"
    assert policy.enabled is True
    assert policy.maximum_allowed_risk == "MEDIUM"