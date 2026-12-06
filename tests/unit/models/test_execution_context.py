from aoqv.models.execution_context import ExecutionContext


def test_execution_context_generates_request_id():

    context = ExecutionContext()

    assert context.request_id is not None
    assert len(context.request_id) > 0


def test_request_ids_are_unique():

    context1 = ExecutionContext()
    context2 = ExecutionContext()

    assert context1.request_id != context2.request_id