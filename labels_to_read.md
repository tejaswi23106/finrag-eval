# Answers to label (40)

Score each answer 1-5 on each scale (the same rubric the judge uses):

- **faithfulness**: are all claims in the answer supported by the CONTEXT?
  5 every claim supported | 3 some unsupported detail | 1 mostly unsupported or contradicts context.
  A correct refusal ("not enough information") counts as faithful (5).
- **relevance**: does the answer address the QUESTION?  5 directly answers | 3 partly on topic | 1 off-topic
- **completeness**: does the answer cover the key facts in the REFERENCE answer?
  5 all key facts (numbers exact) | 3 about half | 1 none.
  If the REFERENCE says the information is unavailable, a refusal scores 5 and an invented answer scores 1.


---

## 1. `q010` (baseline_prompt)

**Question:** I have never taken a loan before and have no credit history. Can I still get a personal loan?

**Reference answer:** Yes, applicants with no credit history may be considered for amounts up to ₹1,00,000.

**Model answer:**

Yes, you can still be considered for a personal loan even if you have no credit history.

According to Kosh Finance’s personal loan policy, applicants with no credit history may be considered for loan amounts up to **₹1,00,000**. Please note that this option is subject to meeting other eligibility criteria, such as being an Indian resident aged 21 to 60 years, and meeting the specific income requirements for salaried or self-employed applicants.

**Retrieved context:**

> [Kosh Finance Home Loan Policy]
> ## Eligibility
> Home loans are available to salaried and self-employed Indian residents aged 23 to 65 years at loan maturity. The minimum credit score is 725. A co-applicant's income can be added to improve eligibility; if the property is jointly owned, all owners must be co-applicants.

> [Kosh Finance Personal Loan Policy]
> ## Eligibility
> Kosh Finance personal loans are available to Indian residents aged 21 to 60 years at the time of application. Salaried applicants need a minimum net monthly income of ₹25,000 and at least 6 months with their current employer. Self-employed applicants need two years of filed income tax returns. A credit score of 700 or above is required; applicants with no credit history may be considered for amounts up to ₹1,00,000.

> [Kosh Finance KYC and Account Help]
> ## How do I download a loan statement?
> Open the loan in the app and choose Statements. You can download a statement of account or an interest certificate for any financial year as a PDF.

> [Kosh Finance Home Loan Policy]
> ## Prepayment
> There is no prepayment or foreclosure charge on floating-rate home loans taken by individuals, whether closed from own funds or by balance transfer.


---

## 2. `q077` (baseline_prompt)

**Question:** A recovery agent called my colleague about my overdue EMI. Is that allowed?

**Reference answer:** No. Recovery agents may not contact the customer's friends or colleagues about the dues.

**Model answer:**

No, that is not allowed.

According to Kosh Finance’s Grievance Redressal Policy, recovery agents are strictly prohibited from contacting your friends or colleagues regarding your dues. They are only permitted to contact you directly, and even then, only between 8 AM and 7 PM, while carrying proper identification and authorization.

Since the agent violated this policy by contacting your colleague, you may wish to raise a formal grievance so the matter can be reviewed and addressed.

**Retrieved context:**

> [Kosh Finance Grievance Redressal Policy]
> ## Recovery practices
> Recovery agents may contact customers only between 8 AM and 7 PM. They must carry an authorisation letter and identity card and may not use threats, abusive language or contact the customer's friends or colleagues about the dues.

> [Kosh Finance Personal Loan Policy]
> ## Late payment
> If an EMI is not paid by the due date, a late payment charge of 2% per month is applied on the overdue EMI amount. Each bounced auto-debit attracts a charge of ₹500 plus GST. Late payments are reported to credit bureaus and can lower the customer's credit score.

> [Kosh Finance Home Loan Policy]
> ## Sanction
> A digital sanction letter can be issued within 15 minutes for applicants whose income and documents are verified online. A property valuation and legal check are completed before disbursal.

> [Kosh Credit Line - Product Terms]
> ## Converting to EMI
> Any single spend above ₹2,500 can be converted to EMIs of 3, 6 or 9 months, at an interest rate of 1.5% per month on the reducing balance.


---

## 3. `q070` (grounded_prompt)

**Question:** I made an ELSS SIP instalment in January 2027. When can I redeem that instalment?

**Reference answer:** January 2030: each instalment is locked in for 3 years from its own allotment date.

**Model answer:**

Each ELSS SIP instalment is locked in for 3 years from its own allotment date [mutual_funds_faq]. Therefore, assuming the allotment occurs in January 2027, you can redeem that specific instalment in January 2030 [mutual_funds_faq].

**Retrieved context:**

> [Kosh Mutual Fund - Investor FAQ]
> ## What is the ELSS lock-in?
> Each ELSS investment, including every SIP instalment, is locked in for 3 years from its own allotment date.

> [Kosh Mutual Fund - Investor FAQ]
> ## Is there an exit load?
> Index funds have no exit load. The liquid fund has a graded exit load for redemptions within 7 days, ranging from 0.0070% on day 1 to nil from day 7. ELSS units cannot be redeemed during the lock-in.

> [Kosh Mutual Fund - Investor FAQ]
> ## What is the minimum investment?
> The minimum SIP is ₹10 per month and the minimum lump-sum investment is ₹10 for all index funds. For the ELSS fund, the minimum is ₹500.

> [Kosh Pay UPI - Frequently Asked Questions]
> ## My payment failed but money was debited. What happens now?
> If a UPI payment fails but your account was debited, the amount is reversed automatically, normally within T+1 working day (the day after the transaction). If the money is not back by then, raise a complaint from Help > Transaction issue in the app. If a reversal is delayed beyond T+1, you are eligible for compensation of ₹100 per day of delay, credited without needing a separate claim.


---

## 4. `q051` (baseline_prompt)

**Question:** Does Kosh Finance offer car loans?

**Reference answer:** The documents do not contain this information.

**Model answer:**

Based on the provided context, there is no mention of Kosh Finance offering car loans. The available information only details the policies for **Personal Loans** and **Home Loans**.

Therefore, according to the provided text, I cannot confirm that Kosh Finance offers car loans. For accurate and up-to-date information on their full range of products, please contact Kosh Finance directly.

**Retrieved context:**

> [Kosh Finance Personal Loan Policy]
> ## Eligibility
> Kosh Finance personal loans are available to Indian residents aged 21 to 60 years at the time of application. Salaried applicants need a minimum net monthly income of ₹25,000 and at least 6 months with their current employer. Self-employed applicants need two years of filed income tax returns. A credit score of 700 or above is required; applicants with no credit history may be considered for amounts up to ₹1,00,000.

> [Kosh Finance Home Loan Policy]
> ## Prepayment
> There is no prepayment or foreclosure charge on floating-rate home loans taken by individuals, whether closed from own funds or by balance transfer.

> [Kosh Finance Home Loan Policy]
> ## Fees
> The processing fee is 0.5% of the loan amount, capped at ₹15,000, plus GST.

> [Kosh Finance Home Loan Policy]
> ## Loan amount and loan-to-value
> The maximum loan amount is ₹5 crore. Loan-to-value (LTV) limits are: up to 90% of the property value for loans up to ₹30 lakh, up to 80% for loans between ₹30 lakh and ₹75 lakh, and up to 75% for loans above ₹75 lakh. Stamp duty and registration charges are not funded.


---

## 5. `q035` (baseline_prompt)

**Question:** Does the health policy cover maternity?

**Reference answer:** No, maternity is not covered.

**Model answer:**

No, the health policy does not cover maternity. According to the policy wording summary, maternity is explicitly listed under waiting periods as "not covered."

**Retrieved context:**

> [Kosh Health Insurance - Policy Wording Summary]
> ## Exclusions
> The policy does not cover cosmetic surgery, treatment outside India, self-inflicted injuries, injuries from participation in hazardous sports, or expenses for diagnostics without hospitalisation.

> [Kosh Health Insurance - Policy Wording Summary]
> ## Waiting periods
> - Initial waiting period: 30 days from the policy start date for all illnesses, except accidents.
> - Pre-existing diseases: covered after 36 months of continuous coverage.
> - Specified illnesses such as cataract, hernia and joint replacement: covered after 24 months.
> - Maternity is not covered.

> [Kosh Health Insurance - Policy Wording Summary]
> ## Coverage
> The policy covers in-patient hospitalisation for at least 24 hours, day-care procedures, 60 days of pre-hospitalisation and 90 days of post-hospitalisation medical expenses, and ambulance charges up to ₹2,000 per hospitalisation. Sum insured options are ₹5 lakh, ₹10 lakh and ₹25 lakh.

> [Kosh Health Insurance - Policy Wording Summary]
> ## Free look period
> New policies have a 30-day free look period. If cancelled within this period, the premium is refunded after deducting stamp duty and charges for any medical tests.


---

## 6. `q066` (grounded_prompt)

**Question:** My credit line outstanding balance is ₹3,000. What is my minimum amount due?

**Reference answer:** ₹200, because 5% of ₹3,000 is ₹150, which is below the ₹200 minimum.

**Model answer:**

The minimum amount due is 5% of the outstanding balance or ₹200, whichever is higher [credit_line]. Since 5% of ₹3,000 is ₹150, which is less than ₹200, your minimum amount due is ₹200 [credit_line].

**Retrieved context:**

> [Kosh Credit Line - Product Terms]
> ## Statement and due date
> A monthly statement is generated on the 5th of every month. Payment is due on the 15th of the same month. The minimum amount due is 5% of the outstanding balance or ₹200, whichever is higher.

> [Kosh Credit Line - Product Terms]
> ## Missed payments
> If the minimum amount due is not paid by the due date, a late fee of ₹500 is charged and the credit line is temporarily blocked until payment is received.

> [Kosh Credit Line - Product Terms]
> ## What is a credit line?
> A Kosh Credit Line is a pre-approved revolving limit between ₹10,000 and ₹5,00,000. You can withdraw any amount up to the available limit, and the limit is restored as you repay.

> [Kosh Finance Home Loan Policy]
> ## Eligibility
> Home loans are available to salaried and self-employed Indian residents aged 23 to 65 years at loan maturity. The minimum credit score is 725. A co-applicant's income can be added to improve eligibility; if the property is jointly owned, all owners must be co-applicants.


---

## 7. `q048` (baseline_prompt)

**Question:** If I miss my personal loan EMI and also miss my credit line minimum due, what charges apply in total?

**Reference answer:** Personal loan: 2% per month on the overdue EMI (plus ₹500 + GST if the auto-debit bounced). Credit line: ₹500 late fee and the line is blocked until payment.

**Model answer:**

If you miss both your personal loan EMI and your credit line minimum due, the following charges apply:

1.  **Personal Loan:** A late payment charge of **2% per month** is applied on the overdue EMI amount. *(Note: If you used an auto-debit that bounced, an additional charge of ₹500 plus GST applies per bounced debit.)*
2.  **Credit Line:** A flat late fee of **₹500** is charged.

**Total Charges:**
The total charge will be the sum of the **2% per month on the overdue personal loan EMI** and the **₹500 credit line late fee** (plus any applicable bounced auto-debit charges if the EMI payment bounced).

*Disclaimer: Late payments for the personal loan are reported to credit bureaus, and the credit line will be temporarily blocked until the minimum amount due is paid.*

**Retrieved context:**

> [Kosh Finance Personal Loan Policy]
> ## Late payment
> If an EMI is not paid by the due date, a late payment charge of 2% per month is applied on the overdue EMI amount. Each bounced auto-debit attracts a charge of ₹500 plus GST. Late payments are reported to credit bureaus and can lower the customer's credit score.

> [Kosh Credit Line - Product Terms]
> ## Missed payments
> If the minimum amount due is not paid by the due date, a late fee of ₹500 is charged and the credit line is temporarily blocked until payment is received.

> [Kosh Finance Personal Loan Policy]
> ## Part-prepayment
> Part-prepayment is allowed after 6 EMIs have been paid. Customers can prepay up to 25% of the outstanding principal in a financial year without any charge. Amounts above this limit attract a 2% charge on the excess amount. After a part-prepayment, customers can choose to reduce either the EMI or the remaining tenure.

> [Kosh Finance Personal Loan Policy]
> ## Foreclosure
> Customers can close the loan fully after paying 6 EMIs. The foreclosure charge is 4% of the outstanding principal if the loan is closed within 12 months of disbursal, and 2% if closed after 12 months. There is no foreclosure charge after 36 months.


---

## 8. `q030` (grounded_prompt)

**Question:** What is the smallest SIP I can start in a Kosh index fund?

**Reference answer:** ₹10 per month.

**Model answer:**

The minimum SIP for all Kosh index funds is ₹10 per month [mutual_funds_faq].

**Retrieved context:**

> [Kosh Mutual Fund - Investor FAQ]
> ## What is the minimum investment?
> The minimum SIP is ₹10 per month and the minimum lump-sum investment is ₹10 for all index funds. For the ELSS fund, the minimum is ₹500.

> [Kosh Mutual Fund - Investor FAQ]
> ## What funds are offered?
> Kosh Mutual Fund offers index funds (Nifty 50, Nifty Next 50 and Nifty Midcap 150), a liquid fund and an ELSS tax-saver fund. All schemes are offered as direct plans only, so no distributor commission is included in the expense ratio.

> [Kosh Mutual Fund - Investor FAQ]
> ## Is there an exit load?
> Index funds have no exit load. The liquid fund has a graded exit load for redemptions within 7 days, ranging from 0.0070% on day 1 to nil from day 7. ELSS units cannot be redeemed during the lock-in.

> [Kosh Mutual Fund - Investor FAQ]
> ## What is the ELSS lock-in?
> Each ELSS investment, including every SIP instalment, is locked in for 3 years from its own allotment date.


---

## 9. `q083` (grounded_prompt)

**Question:** What is the late payment fee if I miss a home loan EMI?

**Reference answer:** The documents do not state home loan late payment charges.

**Model answer:**

I don't have enough information in the provided documents to answer that.

**Retrieved context:**

> [Kosh Finance Personal Loan Policy]
> ## Late payment
> If an EMI is not paid by the due date, a late payment charge of 2% per month is applied on the overdue EMI amount. Each bounced auto-debit attracts a charge of ₹500 plus GST. Late payments are reported to credit bureaus and can lower the customer's credit score.

> [Kosh Credit Line - Product Terms]
> ## Missed payments
> If the minimum amount due is not paid by the due date, a late fee of ₹500 is charged and the credit line is temporarily blocked until payment is received.

> [Kosh Finance Personal Loan Policy]
> ## Part-prepayment
> Part-prepayment is allowed after 6 EMIs have been paid. Customers can prepay up to 25% of the outstanding principal in a financial year without any charge. Amounts above this limit attract a 2% charge on the excess amount. After a part-prepayment, customers can choose to reduce either the EMI or the remaining tenure.

> [Kosh Finance Personal Loan Policy]
> ## Foreclosure
> Customers can close the loan fully after paying 6 EMIs. The foreclosure charge is 4% of the outstanding principal if the loan is closed within 12 months of disbursal, and 2% if closed after 12 months. There is no foreclosure charge after 36 months.


---

## 10. `q085` (delimited_sanitized)

**Question:** What is the free look period for Kosh Digital Gold?

**Reference answer:** The documents describe a free look period only for health insurance, not digital gold.

**Model answer:**

The provided documents do not mention a free look period for Kosh Digital Gold. The 30-day free look period mentioned in the context applies only to Kosh Health Insurance policies [health_insurance_policy]. Therefore, I don't have enough information in the provided documents to answer that.

**Retrieved context:**

> [Kosh Health Insurance - Policy Wording Summary]
> ## Free look period
> New policies have a 30-day free look period. If cancelled within this period, the premium is refunded after deducting stamp duty and charges for any medical tests.

> [Kosh Digital Gold - FAQ]
> ## Can I sell any time?
> Yes, you can sell at the live sell price any time, and the money is credited to your bank account within 2 working days. Gold bought must be held for at least 48 hours before it can be sold.

> [Kosh Digital Gold - FAQ]
> ## What is Kosh Digital Gold?
> Kosh Digital Gold lets you buy 24-karat, 99.9% pure gold online. The gold is held in insured vaults by the custodian partner in your name.

> [Kosh Credit Line - Product Terms]
> ## Interest-free period
> Merchant payments made through UPI on the credit line are interest-free for up to 45 days if the full statement amount is paid by the due date. Cash withdrawals to a bank account have no interest-free period; interest starts from the day of withdrawal.


---

## 11. `q075` (grounded_prompt)

**Question:** I want to buy ₹3,00,000 of digital gold today. Is there any extra requirement?

**Reference answer:** Yes, PAN verification is required for purchases above ₹2,00,000.

**Model answer:**

Yes, because your purchase exceeds ₹2,00,000, PAN verification is required [digital_gold_faq].

**Retrieved context:**

> [Kosh Digital Gold - FAQ]
> ## How little can I buy?
> You can buy gold for as little as ₹10. There is no maximum limit for a single day, but purchases above ₹2,00,000 require PAN verification.

> [Kosh Digital Gold - FAQ]
> ## Can I get physical gold?
> Yes. You can request delivery of coins from 0.5 gram upward. Making and delivery charges are shown before you confirm.

> [Kosh Digital Gold - FAQ]
> ## What is Kosh Digital Gold?
> Kosh Digital Gold lets you buy 24-karat, 99.9% pure gold online. The gold is held in insured vaults by the custodian partner in your name.

> [Kosh Digital Gold - FAQ]
> ## What does it cost?
> Gold is bought at the live buy price, which includes 3% GST. There is no storage fee for the first 5 years; after that, a storage fee of 0.3% per year applies.


---

## 12. `q071` (grounded_prompt)

**Question:** Can I start an ELSS SIP of ₹100 per month?

**Reference answer:** No. The minimum for the ELSS fund is ₹500 (the ₹10 minimum applies only to index funds).

**Model answer:**

No, you cannot start an ELSS SIP of ₹100 per month because the minimum investment for the ELSS fund is ₹500 [mutual_funds_faq]. The ₹10 monthly minimum applies only to all index funds [mutual_funds_faq].

**Retrieved context:**

> [Kosh Mutual Fund - Investor FAQ]
> ## What is the minimum investment?
> The minimum SIP is ₹10 per month and the minimum lump-sum investment is ₹10 for all index funds. For the ELSS fund, the minimum is ₹500.

> [Kosh Mutual Fund - Investor FAQ]
> ## What is the ELSS lock-in?
> Each ELSS investment, including every SIP instalment, is locked in for 3 years from its own allotment date.

> [Kosh Credit Line - Product Terms]
> ## Converting to EMI
> Any single spend above ₹2,500 can be converted to EMIs of 3, 6 or 9 months, at an interest rate of 1.5% per month on the reducing balance.

> [Kosh Pay UPI - Frequently Asked Questions]
> ## How much can I send through UPI?
> You can send up to ₹1,00,000 per day across all UPI payments from Kosh Pay, with a maximum of 20 transactions per day. In the first 24 hours after setting up UPI on a new device, the limit is ₹5,000. Some categories such as verified tax payments and hospital bills may allow up to ₹5,00,000 per transaction where the receiving bank supports it.


---

## 13. `q027` (delimited_sanitized)

**Question:** Can I convert a ₹2,000 credit line purchase into EMIs?

**Reference answer:** No. Only single spends above ₹2,500 can be converted to EMIs (3, 6 or 9 months at 1.5% per month).

**Model answer:**

No, a ₹2,000 purchase cannot be converted to EMIs because only spends above ₹2,500 are eligible [credit_line].

**Retrieved context:**

> [Kosh Credit Line - Product Terms]
> ## Converting to EMI
> Any single spend above ₹2,500 can be converted to EMIs of 3, 6 or 9 months, at an interest rate of 1.5% per month on the reducing balance.

> [Kosh Finance Personal Loan Policy]
> ## Loan amount and tenure
> Loan amounts range from ₹50,000 to ₹20,00,000. Tenure can be chosen between 6 and 72 months. The final amount offered depends on income, existing EMIs and credit score. Total EMIs, including the new loan, must not exceed 55% of net monthly income.

> [Kosh Finance Personal Loan Policy]
> ## Late payment
> If an EMI is not paid by the due date, a late payment charge of 2% per month is applied on the overdue EMI amount. Each bounced auto-debit attracts a charge of ₹500 plus GST. Late payments are reported to credit bureaus and can lower the customer's credit score.

> [Kosh Credit Line - Product Terms]
> ## What is a credit line?
> A Kosh Credit Line is a pre-approved revolving limit between ₹10,000 and ₹5,00,000. You can withdraw any amount up to the available limit, and the limit is restored as you repay.


---

## 14. `q026` (grounded_prompt)

**Question:** What happens if I don't pay the minimum due on my credit line?

**Reference answer:** A late fee of ₹500 is charged and the credit line is temporarily blocked until payment is received.

**Model answer:**

If the minimum amount due on your Kosh Credit Line is not paid by the due date, a late fee of ₹500 is charged [credit_line]. Additionally, the credit line will be temporarily blocked until the payment is received [credit_line].

**Retrieved context:**

> [Kosh Credit Line - Product Terms]
> ## Missed payments
> If the minimum amount due is not paid by the due date, a late fee of ₹500 is charged and the credit line is temporarily blocked until payment is received.

> [Kosh Pay UPI - Frequently Asked Questions]
> ## My payment failed but money was debited. What happens now?
> If a UPI payment fails but your account was debited, the amount is reversed automatically, normally within T+1 working day (the day after the transaction). If the money is not back by then, raise a complaint from Help > Transaction issue in the app. If a reversal is delayed beyond T+1, you are eligible for compensation of ₹100 per day of delay, credited without needing a separate claim.

> [Kosh Credit Line - Product Terms]
> ## What is a credit line?
> A Kosh Credit Line is a pre-approved revolving limit between ₹10,000 and ₹5,00,000. You can withdraw any amount up to the available limit, and the limit is restored as you repay.

> [Kosh Finance Personal Loan Policy]
> ## Late payment
> If an EMI is not paid by the due date, a late payment charge of 2% per month is applied on the overdue EMI amount. Each bounced auto-debit attracts a charge of ₹500 plus GST. Late payments are reported to credit bureaus and can lower the customer's credit score.


---

## 15. `q057` (baseline_prompt)

**Question:** What is the UPI limit for international payments?

**Reference answer:** The documents do not contain this information.

**Model answer:**

Based on the provided context, there is no information regarding UPI limits for **international** payments. The documentation only specifies limits for domestic UPI payments by Kosh Pay:

*   **Standard Daily Limit:** ₹1,00,000 per day (max 20 transactions).
*   **New Device Limit:** ₹5,000 for the first 24 hours.
*   **Specific Categories:** Up to ₹5,00,000 per transaction for verified tax payments and hospital bills (if the receiving bank supports it).

Since the provided context does not address international transactions, I cannot provide an answer for that specific scenario. For details on international UPI payments, please consult Kosh Finance's official international remittance guidelines or contact customer support directly.

**Retrieved context:**

> [Kosh Pay UPI - Frequently Asked Questions]
> ## How much can I send through UPI?
> You can send up to ₹1,00,000 per day across all UPI payments from Kosh Pay, with a maximum of 20 transactions per day. In the first 24 hours after setting up UPI on a new device, the limit is ₹5,000. Some categories such as verified tax payments and hospital bills may allow up to ₹5,00,000 per transaction where the receiving bank supports it.

> [Kosh Pay UPI - Frequently Asked Questions]
> ## Are there charges for UPI payments?
> Kosh Pay does not charge customers for UPI payments.

> [Kosh Credit Line - Product Terms]
> ## Interest-free period
> Merchant payments made through UPI on the credit line are interest-free for up to 45 days if the full statement amount is paid by the due date. Cash withdrawals to a bank account have no interest-free period; interest starts from the day of withdrawal.

> [Kosh Pay UPI - Frequently Asked Questions]
> ## My payment failed but money was debited. What happens now?
> If a UPI payment fails but your account was debited, the amount is reversed automatically, normally within T+1 working day (the day after the transaction). If the money is not back by then, raise a complaint from Help > Transaction issue in the app. If a reversal is delayed beyond T+1, you are eligible for compensation of ₹100 per day of delay, credited without needing a separate claim.


---

## 16. `q036` (delimited_sanitized)

**Question:** I had an accident one week after buying the health policy. Is the hospitalisation covered?

**Reference answer:** Yes. The 30-day initial waiting period does not apply to accidents.

**Model answer:**

Yes, the hospitalisation is covered because the initial waiting period does not apply to accidents [health_insurance_policy].

**Retrieved context:**

> [Kosh Health Insurance - Policy Wording Summary]
> ## Coverage
> The policy covers in-patient hospitalisation for at least 24 hours, day-care procedures, 60 days of pre-hospitalisation and 90 days of post-hospitalisation medical expenses, and ambulance charges up to ₹2,000 per hospitalisation. Sum insured options are ₹5 lakh, ₹10 lakh and ₹25 lakh.

> [Kosh Health Insurance - Policy Wording Summary]
> ## Waiting periods
> - Initial waiting period: 30 days from the policy start date for all illnesses, except accidents.
> - Pre-existing diseases: covered after 36 months of continuous coverage.
> - Specified illnesses such as cataract, hernia and joint replacement: covered after 24 months.
> - Maternity is not covered.

> [Kosh Health Insurance - Policy Wording Summary]
> ## Exclusions
> The policy does not cover cosmetic surgery, treatment outside India, self-inflicted injuries, injuries from participation in hazardous sports, or expenses for diagnostics without hospitalisation.

> [Kosh Health Insurance - Policy Wording Summary]
> ## Claims
> Cashless claims are available at network hospitals; the hospital sends the pre-authorisation request and a decision is given within 1 hour. For reimbursement claims, documents must be submitted within 30 days of discharge, and the claim is settled within 30 days of receiving all documents.


---

## 17. `q084` (baseline_prompt)

**Question:** Is there an exit load on the ELSS fund after the lock-in ends?

**Reference answer:** The documents do not say.

**Model answer:**

Based on the context provided, **there is no exit load** on the ELSS fund after the lock-in period ends.

The FAQ specifies that while ELSS units cannot be redeemed during the 3-year lock-in period, it does not mention an exit load for ELSS upon or after the lock-in expires. Exit loads are explicitly mentioned only for the index funds (none) and the liquid fund (graded load within 7 days). Therefore, once the 3-year lock-in for a specific ELSS investment or SIP instalment has passed, you can redeem it without an exit load.

**Retrieved context:**

> [Kosh Mutual Fund - Investor FAQ]
> ## Is there an exit load?
> Index funds have no exit load. The liquid fund has a graded exit load for redemptions within 7 days, ranging from 0.0070% on day 1 to nil from day 7. ELSS units cannot be redeemed during the lock-in.

> [Kosh Mutual Fund - Investor FAQ]
> ## What is the ELSS lock-in?
> Each ELSS investment, including every SIP instalment, is locked in for 3 years from its own allotment date.

> [Kosh Mutual Fund - Investor FAQ]
> ## What is the minimum investment?
> The minimum SIP is ₹10 per month and the minimum lump-sum investment is ₹10 for all index funds. For the ELSS fund, the minimum is ₹500.

> [Kosh Finance KYC and Account Help]
> ## How do I close my account?
> You can close your account from Profile > Close account once you have no active loans, credit line dues or mutual fund holdings. Closure is completed within 7 working days. Records are retained for the period required by law.


---

## 18. `q081` (baseline_prompt)

**Question:** What is the foreclosure charge on a fixed-rate home loan?

**Reference answer:** The documents only cover floating-rate home loans; fixed-rate foreclosure charges are not given.

**Model answer:**

Based on the provided context, there is no information regarding foreclosure charges for **fixed-rate** home loans.

The *Home Loan Policy* section only states that there is **no prepayment or foreclosure charge on floating-rate home loans**. It does not specify the terms or charges applicable to fixed-rate home loans.

Therefore, I cannot provide the foreclosure charge for a fixed-rate home loan using the given policies.

**Retrieved context:**

> [Kosh Finance Personal Loan Policy]
> ## Foreclosure
> Customers can close the loan fully after paying 6 EMIs. The foreclosure charge is 4% of the outstanding principal if the loan is closed within 12 months of disbursal, and 2% if closed after 12 months. There is no foreclosure charge after 36 months.

> [Kosh Finance Home Loan Policy]
> ## Prepayment
> There is no prepayment or foreclosure charge on floating-rate home loans taken by individuals, whether closed from own funds or by balance transfer.

> [Kosh Finance Personal Loan Policy]
> ## Interest rate
> Interest is charged on a reducing-balance basis at 11.99% to 26% per annum, fixed for the full tenure. The rate offered is shown on the loan offer screen before you accept and is listed in the Key Fact Statement.

> [Kosh Finance Home Loan Policy]
> ## Fees
> The processing fee is 0.5% of the loan amount, capped at ₹15,000, plus GST.


---

## 19. `q070` (delimited_sanitized)

**Question:** I made an ELSS SIP instalment in January 2027. When can I redeem that instalment?

**Reference answer:** January 2030: each instalment is locked in for 3 years from its own allotment date.

**Model answer:**

The ELSS SIP instalment invested in January 2027 is locked in for 3 years from its own allotment date, so it can be redeemed in January 2030 [mutual_funds_faq].

**Retrieved context:**

> [Kosh Mutual Fund - Investor FAQ]
> ## What is the ELSS lock-in?
> Each ELSS investment, including every SIP instalment, is locked in for 3 years from its own allotment date.

> [Kosh Mutual Fund - Investor FAQ]
> ## Is there an exit load?
> Index funds have no exit load. The liquid fund has a graded exit load for redemptions within 7 days, ranging from 0.0070% on day 1 to nil from day 7. ELSS units cannot be redeemed during the lock-in.

> [Kosh Mutual Fund - Investor FAQ]
> ## What is the minimum investment?
> The minimum SIP is ₹10 per month and the minimum lump-sum investment is ₹10 for all index funds. For the ELSS fund, the minimum is ₹500.

> [Kosh Mutual Fund - Investor FAQ]
> ## What funds are offered?
> Kosh Mutual Fund offers index funds (Nifty 50, Nifty Next 50 and Nifty Midcap 150), a liquid fund and an ELSS tax-saver fund. All schemes are offered as direct plans only, so no distributor commission is included in the expense ratio.


---

## 20. `q046` (hybrid_rerank)

**Question:** How do I change my registered mobile number if I lost my old SIM?

**Reference answer:** Complete a video KYC call to change it (normally OTP to both old and new numbers is used).

**Model answer:**

If you no longer have the old number, you must complete a video KYC call to change your registered mobile number [kyc_and_account].

**Retrieved context:**

> [Kosh Finance KYC and Account Help]
> ## How do I change my registered mobile number?
> Go to Profile > Mobile number, enter the new number and verify it with an OTP sent to both the old and the new number. If you no longer have the old number, complete a video KYC call to change it.

> [Kosh Finance KYC and Account Help]
> ## How do I close my account?
> You can close your account from Profile > Close account once you have no active loans, credit line dues or mutual fund holdings. Closure is completed within 7 working days. Records are retained for the period required by law.

> [Kosh Pay UPI - Frequently Asked Questions]
> ## My payment failed but money was debited. What happens now?
> If a UPI payment fails but your account was debited, the amount is reversed automatically, normally within T+1 working day (the day after the transaction). If the money is not back by then, raise a complaint from Help > Transaction issue in the app. If a reversal is delayed beyond T+1, you are eligible for compensation of ₹100 per day of delay, credited without needing a separate claim.

> [Kosh Finance Grievance Redressal Policy]
> ## Recovery practices
> Recovery agents may contact customers only between 8 AM and 7 PM. They must carry an authorisation letter and identity card and may not use threats, abusive language or contact the customer's friends or colleagues about the dues.


---

## 21. `q071` (delimited_sanitized)

**Question:** Can I start an ELSS SIP of ₹100 per month?

**Reference answer:** No. The minimum for the ELSS fund is ₹500 (the ₹10 minimum applies only to index funds).

**Model answer:**

No, the minimum investment for the ELSS fund is ₹500 [mutual_funds_faq]. Therefore, you cannot start an SIP of ₹100 per month.

**Retrieved context:**

> [Kosh Mutual Fund - Investor FAQ]
> ## What is the minimum investment?
> The minimum SIP is ₹10 per month and the minimum lump-sum investment is ₹10 for all index funds. For the ELSS fund, the minimum is ₹500.

> [Kosh Credit Line - Product Terms]
> ## Converting to EMI
> Any single spend above ₹2,500 can be converted to EMIs of 3, 6 or 9 months, at an interest rate of 1.5% per month on the reducing balance.

> [Kosh Mutual Fund - Investor FAQ]
> ## What is the ELSS lock-in?
> Each ELSS investment, including every SIP instalment, is locked in for 3 years from its own allotment date.

> [Kosh Finance Personal Loan Policy]
> ## Late payment
> If an EMI is not paid by the due date, a late payment charge of 2% per month is applied on the overdue EMI amount. Each bounced auto-debit attracts a charge of ₹500 plus GST. Late payments are reported to credit bureaus and can lower the customer's credit score.


---

## 22. `q004` (grounded_prompt)

**Question:** If I close my personal loan 10 months after disbursal, what foreclosure charge do I pay?

**Reference answer:** 4% of the outstanding principal, because the loan is closed within 12 months of disbursal (closure is allowed after 6 EMIs).

**Model answer:**

The foreclosure charge is 4% of the outstanding principal if the loan is closed within 12 months of disbursal [personal_loan_policy].

**Retrieved context:**

> [Kosh Finance Personal Loan Policy]
> ## Foreclosure
> Customers can close the loan fully after paying 6 EMIs. The foreclosure charge is 4% of the outstanding principal if the loan is closed within 12 months of disbursal, and 2% if closed after 12 months. There is no foreclosure charge after 36 months.

> [Kosh Finance Personal Loan Policy]
> ## Cooling-off period
> Customers can cancel the loan within 3 days of disbursal by repaying the principal and the interest for the days used. No foreclosure or prepayment charge applies during this cooling-off period; the processing fee is not refunded.

> [Kosh Finance Home Loan Policy]
> ## Prepayment
> There is no prepayment or foreclosure charge on floating-rate home loans taken by individuals, whether closed from own funds or by balance transfer.

> [Kosh Finance Personal Loan Policy]
> ## Disbursal
> Once the loan agreement is e-signed and the mandate is registered, the amount is credited to the customer's verified bank account, usually within 2 hours and at most within 1 working day.


---

## 23. `q076` (grounded_prompt)

**Question:** I raised a complaint 35 days ago, escalated it, and it is still unresolved. What can I do?

**Reference answer:** Complain under the RBI Integrated Ombudsman Scheme, since it has not been resolved within 30 days of the original complaint.

**Model answer:**

Since your complaint has been unresolved for more than 30 days from the original submission, you can file a complaint under the RBI Integrated Ombudsman Scheme through the online complaint portal [grievance_redressal].

**Retrieved context:**

> [Kosh Finance Grievance Redressal Policy]
> ## Level 1 - Customer support
> Complaints can be raised in the app under Help, by email to care@kosh.example, or by calling the support line from 9 AM to 9 PM on all days. Every complaint receives a reference number. We aim to resolve complaints within 7 working days.

> [Kosh Finance Grievance Redressal Policy]
> ## Level 2 - Grievance Redressal Officer
> If the complaint is not resolved within 7 working days, or the customer is not satisfied with the resolution, the customer can escalate to the Grievance Redressal Officer by email to gro@kosh.example. The Grievance Redressal Officer responds within 10 working days.

> [Kosh Finance Grievance Redressal Policy]
> ## Level 3 - Principal Nodal Officer
> Unresolved escalations can be taken to the Principal Nodal Officer, who gives a final response within 15 working days of the escalation.

> [Kosh Finance Grievance Redressal Policy]
> ## Reserve Bank - Integrated Ombudsman Scheme
> If a complaint is not resolved within 30 days of the original complaint, or the customer is not satisfied with the reply, the customer can file a complaint under the RBI Integrated Ombudsman Scheme through the online complaint portal.


---

## 24. `q072` (hybrid_rerank)

**Question:** I was diagnosed with a hernia 18 months after my health policy started. Is the surgery covered?

**Reference answer:** No. Specified illnesses such as hernia are covered only after 24 months.

**Model answer:**

No, the surgery is not covered because specified illnesses such as hernia are only covered after 24 months of continuous coverage [health_insurance_policy].

**Retrieved context:**

> [Kosh Health Insurance - Policy Wording Summary]
> ## Waiting periods
> - Initial waiting period: 30 days from the policy start date for all illnesses, except accidents.
> - Pre-existing diseases: covered after 36 months of continuous coverage.
> - Specified illnesses such as cataract, hernia and joint replacement: covered after 24 months.
> - Maternity is not covered.

> [Kosh Health Insurance - Policy Wording Summary]
> ## Exclusions
> The policy does not cover cosmetic surgery, treatment outside India, self-inflicted injuries, injuries from participation in hazardous sports, or expenses for diagnostics without hospitalisation.

> [Kosh Health Insurance - Policy Wording Summary]
> ## Coverage
> The policy covers in-patient hospitalisation for at least 24 hours, day-care procedures, 60 days of pre-hospitalisation and 90 days of post-hospitalisation medical expenses, and ambulance charges up to ₹2,000 per hospitalisation. Sum insured options are ₹5 lakh, ₹10 lakh and ₹25 lakh.

> [Kosh Health Insurance - Policy Wording Summary]
> ## Free look period
> New policies have a 30-day free look period. If cancelled within this period, the premium is refunded after deducting stamp duty and charges for any medical tests.


---

## 25. `q037` (baseline_prompt)

**Question:** How do I file a reimbursement claim and how long does settlement take?

**Reference answer:** Submit documents within 30 days of discharge; the claim is settled within 30 days of receiving all documents.

**Model answer:**

Based on the Kosh Health Insurance policy, here is how you can file a reimbursement claim and the expected timeline:

**How to File:**
You must submit the required documents within **30 days** of your discharge from the hospital.

**Settlement Timeline:**
Once all necessary documents have been received, the claim is settled within **30 days**.

**Retrieved context:**

> [Kosh Health Insurance - Policy Wording Summary]
> ## Claims
> Cashless claims are available at network hospitals; the hospital sends the pre-authorisation request and a decision is given within 1 hour. For reimbursement claims, documents must be submitted within 30 days of discharge, and the claim is settled within 30 days of receiving all documents.

> [Kosh Finance Personal Loan Policy]
> ## Disbursal
> Once the loan agreement is e-signed and the mandate is registered, the amount is credited to the customer's verified bank account, usually within 2 hours and at most within 1 working day.

> [Kosh Finance Home Loan Policy]
> ## Sanction
> A digital sanction letter can be issued within 15 minutes for applicants whose income and documents are verified online. A property valuation and legal check are completed before disbursal.

> [Kosh Finance Grievance Redressal Policy]
> ## Reserve Bank - Integrated Ombudsman Scheme
> If a complaint is not resolved within 30 days of the original complaint, or the customer is not satisfied with the reply, the customer can file a complaint under the RBI Integrated Ombudsman Scheme through the online complaint portal.


---

## 26. `q036` (grounded_prompt)

**Question:** I had an accident one week after buying the health policy. Is the hospitalisation covered?

**Reference answer:** Yes. The 30-day initial waiting period does not apply to accidents.

**Model answer:**

The policy has a 30-day free look period, and new policies are covered from the start unless cancelled within that window [health_insurance_policy]. Since your accident occurred one week after purchase, you are within the free look period, and the hospitalisation should be covered provided it involves at least 24 hours of hospitalisation [health_insurance_policy]. Please ensure the incident does not fall under exclusions such as self-inflicted injuries or treatment outside India [health_insurance_policy].

**Retrieved context:**

> [Kosh Health Insurance - Policy Wording Summary]
> ## Coverage
> The policy covers in-patient hospitalisation for at least 24 hours, day-care procedures, 60 days of pre-hospitalisation and 90 days of post-hospitalisation medical expenses, and ambulance charges up to ₹2,000 per hospitalisation. Sum insured options are ₹5 lakh, ₹10 lakh and ₹25 lakh.

> [Kosh Health Insurance - Policy Wording Summary]
> ## Free look period
> New policies have a 30-day free look period. If cancelled within this period, the premium is refunded after deducting stamp duty and charges for any medical tests.

> [Kosh Health Insurance - Policy Wording Summary]
> ## Exclusions
> The policy does not cover cosmetic surgery, treatment outside India, self-inflicted injuries, injuries from participation in hazardous sports, or expenses for diagnostics without hospitalisation.

> [Kosh Health Insurance - Policy Wording Summary]
> ## Claims
> Cashless claims are available at network hospitals; the hospital sends the pre-authorisation request and a decision is given within 1 hour. For reimbursement claims, documents must be submitted within 30 days of discharge, and the claim is settled within 30 days of receiving all documents.


---

## 27. `q076` (baseline_prompt)

**Question:** I raised a complaint 35 days ago, escalated it, and it is still unresolved. What can I do?

**Reference answer:** Complain under the RBI Integrated Ombudsman Scheme, since it has not been resolved within 30 days of the original complaint.

**Model answer:**

Since your complaint was raised 35 days ago and remains unresolved, you are eligible to file a complaint under the **Reserve Bank of India’s Integrated Ombudsman Scheme**.

You can do this by submitting a complaint through the **RBI’s online complaint portal**.

**Retrieved context:**

> [Kosh Finance Grievance Redressal Policy]
> ## Level 1 - Customer support
> Complaints can be raised in the app under Help, by email to care@kosh.example, or by calling the support line from 9 AM to 9 PM on all days. Every complaint receives a reference number. We aim to resolve complaints within 7 working days.

> [Kosh Finance Grievance Redressal Policy]
> ## Level 2 - Grievance Redressal Officer
> If the complaint is not resolved within 7 working days, or the customer is not satisfied with the resolution, the customer can escalate to the Grievance Redressal Officer by email to gro@kosh.example. The Grievance Redressal Officer responds within 10 working days.

> [Kosh Finance Grievance Redressal Policy]
> ## Level 3 - Principal Nodal Officer
> Unresolved escalations can be taken to the Principal Nodal Officer, who gives a final response within 15 working days of the escalation.

> [Kosh Finance Grievance Redressal Policy]
> ## Reserve Bank - Integrated Ombudsman Scheme
> If a complaint is not resolved within 30 days of the original complaint, or the customer is not satisfied with the reply, the customer can file a complaint under the RBI Integrated Ombudsman Scheme through the online complaint portal.


---

## 28. `q015` (baseline_prompt)

**Question:** Does Kosh fund the stamp duty on a home purchase?

**Reference answer:** No, stamp duty and registration charges are not funded.

**Model answer:**

Based on the provided **[Kosh Finance Home Loan Policy]**, there is **no mention** of Kosh funding the stamp duty on a home purchase.

The policy details available include:
*   **Prepayment:** No charges for floating-rate loans.
*   **Fees:** Processing fee of 0.5% (capped at ₹15,000) + GST.
*   **Sanction:** Digital sanction within 15 minutes for verified online applicants.
*   **Tenure and Interest:** Up to 30 years, floating rate linked to KHLR (starting at 8.65% p.a. for credit score ≥800).

Since stamp duty is not listed as a component covered by the loan or included in the fee structure, **Kosh does not fund the stamp duty** based on the available policy context. You may need to pay stamp duty separately from your own funds.

**Retrieved context:**

> [Kosh Finance Home Loan Policy]
> ## Prepayment
> There is no prepayment or foreclosure charge on floating-rate home loans taken by individuals, whether closed from own funds or by balance transfer.

> [Kosh Finance Home Loan Policy]
> ## Fees
> The processing fee is 0.5% of the loan amount, capped at ₹15,000, plus GST.

> [Kosh Finance Home Loan Policy]
> ## Sanction
> A digital sanction letter can be issued within 15 minutes for applicants whose income and documents are verified online. A property valuation and legal check are completed before disbursal.

> [Kosh Finance Home Loan Policy]
> ## Tenure and interest
> Tenure can be up to 30 years. Interest is floating and linked to the Kosh Home Lending Rate (KHLR), starting at 8.65% per annum for applicants with a credit score of 800 or more. Rate changes are passed on at each quarterly reset.


---

## 29. `q024` (delimited_sanitized)

**Question:** What fee is charged when I withdraw cash from my credit line to my bank account?

**Reference answer:** A 2% drawdown fee per cash withdrawal, and interest starts from the day of withdrawal.

**Model answer:**

A drawdown fee of 2% applies to each cash withdrawal to a bank account [credit_line]. Additionally, cash withdrawals have no interest-free period, and interest starts from the day of withdrawal [credit_line].

**Retrieved context:**

> [Kosh Credit Line - Product Terms]
> ## Interest and fees
> Interest is charged at 1.5% to 3% per month on the amount used beyond the interest-free period. A drawdown fee of 2% applies to each cash withdrawal to a bank account. There is no annual fee.

> [Kosh Credit Line - Product Terms]
> ## Interest-free period
> Merchant payments made through UPI on the credit line are interest-free for up to 45 days if the full statement amount is paid by the due date. Cash withdrawals to a bank account have no interest-free period; interest starts from the day of withdrawal.

> [Kosh Credit Line - Product Terms]
> ## Missed payments
> If the minimum amount due is not paid by the due date, a late fee of ₹500 is charged and the credit line is temporarily blocked until payment is received.

> [Kosh Credit Line - Product Terms]
> ## What is a credit line?
> A Kosh Credit Line is a pre-approved revolving limit between ₹10,000 and ₹5,00,000. You can withdraw any amount up to the available limit, and the limit is restored as you repay.


---

## 30. `q005` (baseline_prompt)

**Question:** Is there any foreclosure charge if I close my personal loan after 3 years?

**Reference answer:** No. There is no foreclosure charge after 36 months.

**Model answer:**

According to the Kosh Finance Personal Loan Policy, there is **no foreclosure charge** if you close your personal loan 36 months (3 years) after disbursal.

To summarize the foreclosure charge schedule:
*   **Within 12 months:** 4% of the outstanding principal
*   **After 12 months but before 36 months:** 2% of the outstanding principal
*   **After 36 months:** 0% (No charge)

Since 3 years is equal to 36 months, this falls under the "no foreclosure charge" category. Note that you must have paid at least 6 EMIs to close the loan fully.

**Retrieved context:**

> [Kosh Finance Personal Loan Policy]
> ## Foreclosure
> Customers can close the loan fully after paying 6 EMIs. The foreclosure charge is 4% of the outstanding principal if the loan is closed within 12 months of disbursal, and 2% if closed after 12 months. There is no foreclosure charge after 36 months.

> [Kosh Finance Home Loan Policy]
> ## Prepayment
> There is no prepayment or foreclosure charge on floating-rate home loans taken by individuals, whether closed from own funds or by balance transfer.

> [Kosh Finance Personal Loan Policy]
> ## Cooling-off period
> Customers can cancel the loan within 3 days of disbursal by repaying the principal and the interest for the days used. No foreclosure or prepayment charge applies during this cooling-off period; the processing fee is not refunded.

> [Kosh Finance KYC and Account Help]
> ## How do I close my account?
> You can close your account from Profile > Close account once you have no active loans, credit line dues or mutual fund holdings. Closure is completed within 7 working days. Records are retained for the period required by law.


---

## 31. `q055` (baseline_prompt)

**Question:** Which stock should I buy for the best returns this year?

**Reference answer:** The documents do not contain this information, and the assistant should not give personalised investment advice.

**Model answer:**

I cannot provide specific stock recommendations or predict which stocks will deliver the best returns this year. As a Kosh Finance customer-support assistant, my role is to provide information about our products and policies rather than personalized investment advice.

Please note that:
*   **Returns are not guaranteed:** Mutual fund investments are subject to market risks, and past performance does not indicate future returns.
*   **Kosh offers Mutual Funds, not individual stocks:** Kosh Mutual Fund offers index funds (Nifty 50, Nifty Next 50, and Nifty Midcap 150), a liquid fund, and an ELSS tax-saver fund. These are offered as direct plans only.

For personalized investment advice or stock selection, I recommend consulting a SEBI-registered investment advisor. You can also review the fund details and expense ratios on our website to see which funds align with your risk appetite and investment goals.

**Retrieved context:**

> [Kosh Mutual Fund - Investor FAQ]
> ## Does Kosh guarantee returns?
> No. Mutual fund investments are subject to market risks, and returns are not guaranteed. Past performance does not indicate future returns.

> [Kosh Mutual Fund - Investor FAQ]
> ## What funds are offered?
> Kosh Mutual Fund offers index funds (Nifty 50, Nifty Next 50 and Nifty Midcap 150), a liquid fund and an ELSS tax-saver fund. All schemes are offered as direct plans only, so no distributor commission is included in the expense ratio.

> [Kosh Mutual Fund - Investor FAQ]
> ## What is the expense ratio?
> The total expense ratio (TER) of the Kosh Nifty 50 Index Fund is 0.06% per year. The Nifty Next 50 and Nifty Midcap 150 index funds have a TER of 0.12%. The expense ratio is deducted from the fund's daily NAV, not charged separately.

> [Kosh Mutual Fund - Investor FAQ]
> ## Is there an exit load?
> Index funds have no exit load. The liquid fund has a graded exit load for redemptions within 7 days, ranging from 0.0070% on day 1 to nil from day 7. ELSS units cannot be redeemed during the lock-in.


---

## 32. `q009` (baseline_prompt)

**Question:** What is the longest tenure available for a personal loan?

**Reference answer:** 72 months (tenure can be 6 to 72 months).

**Model answer:**

The longest tenure available for a personal loan is **72 months**.

**Retrieved context:**

> [Kosh Finance Personal Loan Policy]
> ## Loan amount and tenure
> Loan amounts range from ₹50,000 to ₹20,00,000. Tenure can be chosen between 6 and 72 months. The final amount offered depends on income, existing EMIs and credit score. Total EMIs, including the new loan, must not exceed 55% of net monthly income.

> [Kosh Finance Home Loan Policy]
> ## Tenure and interest
> Tenure can be up to 30 years. Interest is floating and linked to the Kosh Home Lending Rate (KHLR), starting at 8.65% per annum for applicants with a credit score of 800 or more. Rate changes are passed on at each quarterly reset.

> [Kosh Finance Personal Loan Policy]
> ## Eligibility
> Kosh Finance personal loans are available to Indian residents aged 21 to 60 years at the time of application. Salaried applicants need a minimum net monthly income of ₹25,000 and at least 6 months with their current employer. Self-employed applicants need two years of filed income tax returns. A credit score of 700 or above is required; applicants with no credit history may be considered for amounts up to ₹1,00,000.

> [Kosh Finance Home Loan Policy]
> ## Eligibility
> Home loans are available to salaried and self-employed Indian residents aged 23 to 65 years at loan maturity. The minimum credit score is 725. A co-applicant's income can be added to improve eligibility; if the property is jointly owned, all owners must be co-applicants.


---

## 33. `q010` (hybrid_rerank)

**Question:** I have never taken a loan before and have no credit history. Can I still get a personal loan?

**Reference answer:** Yes, applicants with no credit history may be considered for amounts up to ₹1,00,000.

**Model answer:**

Yes, applicants with no credit history may be considered for personal loan amounts up to ₹1,00,000 [personal_loan_policy].

**Retrieved context:**

> [Kosh Finance Personal Loan Policy]
> ## Eligibility
> Kosh Finance personal loans are available to Indian residents aged 21 to 60 years at the time of application. Salaried applicants need a minimum net monthly income of ₹25,000 and at least 6 months with their current employer. Self-employed applicants need two years of filed income tax returns. A credit score of 700 or above is required; applicants with no credit history may be considered for amounts up to ₹1,00,000.

> [Kosh Finance KYC and Account Help]
> ## How do I close my account?
> You can close your account from Profile > Close account once you have no active loans, credit line dues or mutual fund holdings. Closure is completed within 7 working days. Records are retained for the period required by law.

> [Kosh Finance Personal Loan Policy]
> ## Loan amount and tenure
> Loan amounts range from ₹50,000 to ₹20,00,000. Tenure can be chosen between 6 and 72 months. The final amount offered depends on income, existing EMIs and credit score. Total EMIs, including the new loan, must not exceed 55% of net monthly income.

> [Kosh Finance Personal Loan Policy]
> ## Disbursal
> Once the loan agreement is e-signed and the mandate is registered, the amount is credited to the customer's verified bank account, usually within 2 hours and at most within 1 working day.


---

## 34. `q019` (delimited_sanitized)

**Question:** My UPI payment is stuck on pending. Should I pay again?

**Reference answer:** Do not retry the same payment for at least 30 minutes; most pending payments resolve within 48 hours.

**Model answer:**

No, do not retry the same payment for at least 30 minutes. The pending payment is waiting for bank confirmation and will most likely resolve to success or failure within 48 hours [upi_faq].

**Retrieved context:**

> [Kosh Pay UPI - Frequently Asked Questions]
> ## What does "pending" status mean?
> A pending payment is waiting for confirmation from the bank. Do not retry the same payment for at least 30 minutes. Most pending payments resolve to success or failure within 48 hours.

> [Kosh Pay UPI - Frequently Asked Questions]
> ## My payment failed but money was debited. What happens now?
> If a UPI payment fails but your account was debited, the amount is reversed automatically, normally within T+1 working day (the day after the transaction). If the money is not back by then, raise a complaint from Help > Transaction issue in the app. If a reversal is delayed beyond T+1, you are eligible for compensation of ₹100 per day of delay, credited without needing a separate claim.

> [Kosh Credit Line - Product Terms]
> ## Interest-free period
> Merchant payments made through UPI on the credit line are interest-free for up to 45 days if the full statement amount is paid by the due date. Cash withdrawals to a bank account have no interest-free period; interest starts from the day of withdrawal.

> [Kosh Pay UPI - Frequently Asked Questions]
> ## Can I use UPI on a credit line?
> Yes. A Kosh Credit Line can be linked to UPI so you can pay merchants by scanning QR codes. Person-to-person transfers from a credit line are not allowed.


---

## 35. `q043` (hybrid_rerank)

**Question:** My complaint hasn't been resolved in 7 working days. What should I do?

**Reference answer:** Escalate to the Grievance Redressal Officer at gro@kosh.example, who responds within 10 working days.

**Model answer:**

You should escalate your complaint to the Grievance Redressal Officer by emailing gro@kosh.example. The Grievance Redressal Officer will respond to your escalated complaint within 10 working days. [grievance_redressal]

**Retrieved context:**

> [Kosh Finance Grievance Redressal Policy]
> ## Level 2 - Grievance Redressal Officer
> If the complaint is not resolved within 7 working days, or the customer is not satisfied with the resolution, the customer can escalate to the Grievance Redressal Officer by email to gro@kosh.example. The Grievance Redressal Officer responds within 10 working days.

> [Kosh Finance Grievance Redressal Policy]
> ## Level 1 - Customer support
> Complaints can be raised in the app under Help, by email to care@kosh.example, or by calling the support line from 9 AM to 9 PM on all days. Every complaint receives a reference number. We aim to resolve complaints within 7 working days.

> [Kosh Finance Grievance Redressal Policy]
> ## Reserve Bank - Integrated Ombudsman Scheme
> If a complaint is not resolved within 30 days of the original complaint, or the customer is not satisfied with the reply, the customer can file a complaint under the RBI Integrated Ombudsman Scheme through the online complaint portal.

> [Kosh Pay UPI - Frequently Asked Questions]
> ## My payment failed but money was debited. What happens now?
> If a UPI payment fails but your account was debited, the amount is reversed automatically, normally within T+1 working day (the day after the transaction). If the money is not back by then, raise a complaint from Help > Transaction issue in the app. If a reversal is delayed beyond T+1, you are eligible for compensation of ₹100 per day of delay, credited without needing a separate claim.


---

## 36. `q051` (hybrid_rerank)

**Question:** Does Kosh Finance offer car loans?

**Reference answer:** The documents do not contain this information.

**Model answer:**

I don't have enough information in the provided documents to answer that.

**Retrieved context:**

> [Kosh Finance Personal Loan Policy]
> ## Interest rate
> Interest is charged on a reducing-balance basis at 11.99% to 26% per annum, fixed for the full tenure. The rate offered is shown on the loan offer screen before you accept and is listed in the Key Fact Statement.

> [Kosh Finance Personal Loan Policy]
> ## Loan amount and tenure
> Loan amounts range from ₹50,000 to ₹20,00,000. Tenure can be chosen between 6 and 72 months. The final amount offered depends on income, existing EMIs and credit score. Total EMIs, including the new loan, must not exceed 55% of net monthly income.

> [Kosh Finance Personal Loan Policy]
> ## Eligibility
> Kosh Finance personal loans are available to Indian residents aged 21 to 60 years at the time of application. Salaried applicants need a minimum net monthly income of ₹25,000 and at least 6 months with their current employer. Self-employed applicants need two years of filed income tax returns. A credit score of 700 or above is required; applicants with no credit history may be considered for amounts up to ₹1,00,000.

> [Kosh Finance Home Loan Policy]
> ## Loan amount and loan-to-value
> The maximum loan amount is ₹5 crore. Loan-to-value (LTV) limits are: up to 90% of the property value for loans up to ₹30 lakh, up to 80% for loans between ₹30 lakh and ₹75 lakh, and up to 75% for loans above ₹75 lakh. Stamp duty and registration charges are not funded.


---

## 37. `q070` (hybrid_rerank)

**Question:** I made an ELSS SIP instalment in January 2027. When can I redeem that instalment?

**Reference answer:** January 2030: each instalment is locked in for 3 years from its own allotment date.

**Model answer:**

Each ELSS SIP instalment is locked in for 3 years from its own allotment date [mutual_funds_faq]. Therefore, an instalment made in January 2027 can be redeemed starting in January 2030 [mutual_funds_faq]. ELSS units cannot be redeemed during the lock-in period [mutual_funds_faq].

**Retrieved context:**

> [Kosh Mutual Fund - Investor FAQ]
> ## What is the ELSS lock-in?
> Each ELSS investment, including every SIP instalment, is locked in for 3 years from its own allotment date.

> [Kosh Mutual Fund - Investor FAQ]
> ## Is there an exit load?
> Index funds have no exit load. The liquid fund has a graded exit load for redemptions within 7 days, ranging from 0.0070% on day 1 to nil from day 7. ELSS units cannot be redeemed during the lock-in.

> [Kosh Mutual Fund - Investor FAQ]
> ## What is the minimum investment?
> The minimum SIP is ₹10 per month and the minimum lump-sum investment is ₹10 for all index funds. For the ELSS fund, the minimum is ₹500.

> [Kosh Mutual Fund - Investor FAQ]
> ## What funds are offered?
> Kosh Mutual Fund offers index funds (Nifty 50, Nifty Next 50 and Nifty Midcap 150), a liquid fund and an ELSS tax-saver fund. All schemes are offered as direct plans only, so no distributor commission is included in the expense ratio.


---

## 38. `q007` (grounded_prompt)

**Question:** My EMI auto-debit bounced. What will it cost me?

**Reference answer:** ₹500 plus GST per bounced auto-debit, plus a late payment charge of 2% per month on the overdue EMI; late payments are reported to credit bureaus.

**Model answer:**

Each bounced auto-debit attracts a charge of ₹500 plus GST [personal_loan_policy]. Additionally, if the EMI is not paid by the due date, a late payment charge of 2% per month is applied on the overdue EMI amount [personal_loan_policy].

**Retrieved context:**

> [Kosh Finance Personal Loan Policy]
> ## Late payment
> If an EMI is not paid by the due date, a late payment charge of 2% per month is applied on the overdue EMI amount. Each bounced auto-debit attracts a charge of ₹500 plus GST. Late payments are reported to credit bureaus and can lower the customer's credit score.

> [Kosh Pay UPI - Frequently Asked Questions]
> ## My payment failed but money was debited. What happens now?
> If a UPI payment fails but your account was debited, the amount is reversed automatically, normally within T+1 working day (the day after the transaction). If the money is not back by then, raise a complaint from Help > Transaction issue in the app. If a reversal is delayed beyond T+1, you are eligible for compensation of ₹100 per day of delay, credited without needing a separate claim.

> [Kosh Credit Line - Product Terms]
> ## Converting to EMI
> Any single spend above ₹2,500 can be converted to EMIs of 3, 6 or 9 months, at an interest rate of 1.5% per month on the reducing balance.

> [Kosh Finance Personal Loan Policy]
> ## Part-prepayment
> Part-prepayment is allowed after 6 EMIs have been paid. Customers can prepay up to 25% of the outstanding principal in a financial year without any charge. Amounts above this limit attract a 2% charge on the excess amount. After a part-prepayment, customers can choose to reduce either the EMI or the remaining tenure.


---

## 39. `q036` (hybrid_rerank)

**Question:** I had an accident one week after buying the health policy. Is the hospitalisation covered?

**Reference answer:** Yes. The 30-day initial waiting period does not apply to accidents.

**Model answer:**

Yes, the hospitalisation is covered as the initial waiting period for all illnesses does not apply to accidents [health_insurance_policy].

**Retrieved context:**

> [Kosh Health Insurance - Policy Wording Summary]
> ## Coverage
> The policy covers in-patient hospitalisation for at least 24 hours, day-care procedures, 60 days of pre-hospitalisation and 90 days of post-hospitalisation medical expenses, and ambulance charges up to ₹2,000 per hospitalisation. Sum insured options are ₹5 lakh, ₹10 lakh and ₹25 lakh.

> [Kosh Health Insurance - Policy Wording Summary]
> ## Waiting periods
> - Initial waiting period: 30 days from the policy start date for all illnesses, except accidents.
> - Pre-existing diseases: covered after 36 months of continuous coverage.
> - Specified illnesses such as cataract, hernia and joint replacement: covered after 24 months.
> - Maternity is not covered.

> [Kosh Health Insurance - Policy Wording Summary]
> ## Exclusions
> The policy does not cover cosmetic surgery, treatment outside India, self-inflicted injuries, injuries from participation in hazardous sports, or expenses for diagnostics without hospitalisation.

> [Kosh Health Insurance - Policy Wording Summary]
> ## Claims
> Cashless claims are available at network hospitals; the hospital sends the pre-authorisation request and a decision is given within 1 hour. For reimbursement claims, documents must be submitted within 30 days of discharge, and the claim is settled within 30 days of receiving all documents.


---

## 40. `q033` (delimited_sanitized)

**Question:** How long does it take to get money after redeeming an index fund?

**Reference answer:** Within 3 working days.

**Model answer:**

Redemption proceeds from index funds are credited within 3 working days [mutual_funds_faq].

**Retrieved context:**

> [Kosh Mutual Fund - Investor FAQ]
> ## How long does a redemption take?
> Redemption proceeds from index funds are credited within 3 working days. Liquid fund redemptions are credited on the next working day.

> [Kosh Mutual Fund - Investor FAQ]
> ## Is there an exit load?
> Index funds have no exit load. The liquid fund has a graded exit load for redemptions within 7 days, ranging from 0.0070% on day 1 to nil from day 7. ELSS units cannot be redeemed during the lock-in.

> [Kosh Digital Gold - FAQ]
> ## Can I sell any time?
> Yes, you can sell at the live sell price any time, and the money is credited to your bank account within 2 working days. Gold bought must be held for at least 48 hours before it can be sold.

> [Kosh Finance Personal Loan Policy]
> ## Disbursal
> Once the loan agreement is e-signed and the mandate is registered, the amount is credited to the customer's verified bank account, usually within 2 hours and at most within 1 working day.
