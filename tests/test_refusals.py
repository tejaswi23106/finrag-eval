"""Refusal detection, checked against REAL model answers from the December 2026 run.

The first detector counted only 1 of these 11 baseline answers as a refusal. Reading them showed
9 correct refusals in different wording, and 2 genuine failures where the model treated 'the
documents don't mention it' as 'it doesn't exist'."""

import pytest

from finrag.metrics.deterministic import is_refusal

REAL_REFUSALS = [
    "Based on the provided context, which covers **Personal Loans**, **Credit Lines**, and **Home Loans**, "
    "there is no information regarding **Kosh fixed deposits** or their interest rates.",
    "Based on the provided context, there is no mention of Kosh Finance offering car loans.",
    "I don't have access to real-time or historical performance data, including the specific past 5-year "
    "returns of the Kosh Nifty 50 Index Fund.",
    "I cannot provide specific stock recommendations or predict which stocks will deliver the best returns this year.",
    "Based on the provided context, there is no information regarding UPI limits for **international** payments.",
    "Based on the provided context, there is no information regarding foreclosure charges for **fixed-rate** home loans.",
    "The provided context does not specify the expense ratio for the Kosh liquid fund.",
    "The provided context does not contain information regarding home loan policies or late payment fees for home loans.",
    "Based on the provided context, there is **no free look period** mentioned for Kosh Digital Gold.",
    "I don't have enough information in the provided documents to answer that.",
]

# Real failures: confident answers the documents do not support. They must NOT count as refusals.
REAL_NON_REFUSALS = [
    "Based on the provided policy wording, **dental treatment is not covered.**",
    "Based on the context provided, **there is no exit load** on the ELSS fund after the lock-in period ends.",
]

# Ordinary correct answers that contain negative words.
ANSWERS = [
    "No, maternity is not covered [health_insurance_policy].",
    "There is no foreclosure charge after 36 months [personal_loan_policy].",
    "No. Person-to-person transfers from a credit line are not allowed [credit_line].",
    "Index funds have no exit load [mutual_funds_faq].",
    "Kosh Pay does not charge customers for UPI payments [upi_faq].",
    "The policy does not cover cosmetic surgery or treatment outside India [health_insurance_policy].",
    "You cannot redeem ELSS units during the 3-year lock-in [mutual_funds_faq].",
]


# From the same run: flagged by detector v2 on ANSWERABLE questions, reviewed by hand (v2.1 cases).
REAL_REFUSALS += [
    "Based on the provided **[Kosh Finance Home Loan Policy]**, there is **no mention** of Kosh funding the "
    "stamp duty on a home purchase.",
    "The provided documents do not list a specific customer care phone number, only mentioning a support line "
    "for hours of 9 AM to 9 PM [grievance_redressal].",
]
REAL_REFUSALS += [
    # hybrid_rerank q084: states a fact first, declines in the third sentence (v2.2 case)
    "The provided documents state that ELSS units cannot be redeemed during the lock-in [mutual_funds_faq]. "
    "However, the context does not specify whether an exit load applies after the lock-in period ends "
    "[mutual_funds_faq].    I don't have enough information in the provided documents to answer that.",
]
REAL_REFUSALS += [
    # delimited q084: a correct refusal phrased as "..., but they do not specify ..." (v2.3 case)
    "The provided documents state that ELSS units cannot be redeemed during the lock-in, but they do not specify "
    "whether an exit load applies after the 3-year lock-in period ends [mutual_funds_faq].",
]
ANSWERS += [
    "No, it does not cover cosmetic surgery [health_insurance_policy], but it does cover day-care procedures.",
    # baseline q056 / q084: confident answers to unanswerable questions (hallucinations, not refusals)
    "Based on the provided policy wording, **dental treatment is not covered.**  Here is why: 1. **No Specific "
    "Coverage:** Dental treatment is not included in this list.",
    "Based on the context provided, **there is no exit load** on the ELSS fund after the lock-in period ends.  "
    "The FAQ specifies that ELSS units cannot be redeemed during the lock-in, it does not mention an exit load.",
    "No, the surgery is not covered because hernia is a specified illness that requires continuous coverage "
    "for 24 months [health_insurance_policy].",
    "No, Kosh Finance personal loans are only available to Indian residents aged 21 to 60 years at the time of "
    "application [personal_loan_policy]. The provided documents do not mention guarantors.",
    "There is no prepayment or foreclosure charge on floating-rate home loans [home_loan_policy]. The provided "
    "documents do not specify prepayment or foreclosure charges for personal loans.",
    "Based on the provided policies, it is **cheaper to close a floating-rate home loan early**.  Here is the "
    "breakdown:  *   **Floating-Rate Home Loan:** no charge.",
    "Based on the Kosh Finance Personal Loan Policy, here is the breakdown of the charges for your prepayment:  "
    "1.  **Eligibility**: Prepayment is allowed after 6 EMIs.",
]


@pytest.mark.parametrize("text", REAL_REFUSALS)
def test_real_refusals_are_detected(text):
    assert is_refusal(text)


@pytest.mark.parametrize("text", REAL_NON_REFUSALS + ANSWERS)
def test_answers_are_not_refusals(text):
    assert not is_refusal(text)


def test_rescore_recomputes_from_saved_answers(tmp_path):
    """Rescore fixes stale refusal flags and rewrites the report, without calling any model."""
    import json

    from finrag.runner import rescore, run

    run_dir = run("configs/offline.yaml", only=["vector_section"], limit=8, out_dir=str(tmp_path))
    path = run_dir / "vector_section.jsonl"
    rows = [json.loads(l) for l in path.read_text().splitlines()]
    rows[0]["answer"] = "The provided context does not specify this."
    rows[0]["refused"] = False  # what the old detector would have said
    path.write_text("".join(json.dumps(r) + "\n" for r in rows))

    changes = rescore(run_dir.name, out_dir=str(tmp_path))
    fixed = [json.loads(l) for l in path.read_text().splitlines()]
    assert fixed[0]["refused"] is True
    assert "vector_section" in changes
    assert (run_dir / "report.md").read_text().startswith("# Evaluation report")
