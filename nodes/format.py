from gen.messages_pb2 import FormatInput, FormatOutput
from gen.axiom_context import AxiomContext


def format(ax: AxiomContext, input: FormatInput) -> FormatOutput:
    """A deterministic Generic node (ADR-122) that reads its generalized port
    fields BY NAME — no protobuf wire decoding. It echoes the subject unchanged
    and returns the body prefixed with "seen: ". An Instance maps a flow's own
    concrete message onto these {subject, body} fields; the transform makes the
    round trip observable: a caller can assert BOTH that the input-facade reshape
    delivered the mapped fields (subject echoed) AND that the output-facade
    reshape carried the transformed value back (body prefixed).
    """
    ax.log.info("format node invoked", subject=input.subject)
    return FormatOutput(
        subject=input.subject,
        body="seen: " + input.body,
    )
