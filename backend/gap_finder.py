def detect_gaps(chunks):

    gaps = []

    combined_text = " ".join(chunks).lower()

    # simple heuristic rules
    if "transformer" not in combined_text:
        gaps.append("Transformer-based approaches appear underexplored.")

    if "self-supervised" not in combined_text:
        gaps.append("Self-supervised learning is rarely discussed.")

    if "cross dataset" not in combined_text:
        gaps.append("Cross-dataset evaluation is limited.")

    if "multi-modal" not in combined_text:
        gaps.append("Multi-modal learning approaches are missing.")

    if len(gaps) == 0:
        gaps.append("No obvious gaps detected. Consider exploring new hybrid methods.")

    return gaps