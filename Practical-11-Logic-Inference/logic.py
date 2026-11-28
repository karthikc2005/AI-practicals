
def inference(p, q):
    facts = []

    if p:
        facts.append("P is True")

    if q:
        facts.append("Q is True")

    if p and q:
        facts.append("P AND Q is True")

    if p or q:
        facts.append("P OR Q is True")

    if not p:
        facts.append("NOT P is True")

    if not q:
        facts.append("NOT Q is True")

    if not p or q:
        facts.append("P implies Q is True")

    return facts
