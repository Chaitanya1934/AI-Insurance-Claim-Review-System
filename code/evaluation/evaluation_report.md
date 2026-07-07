# Evaluation Report

## Final Strategy

The final system uses a multi-agent architecture:

1. Claim Analyzer

   * Extracts the user's actual claim from the conversation.

2. Image Analyzer

   * Uses Gemini 2.5 Flash Vision to identify:

     * issue_type
     * object_part
     * severity
     * claim_object

3. Evidence Validator

   * Determines whether sufficient visual evidence exists.

4. Risk Assessor

   * Uses user history information to generate risk flags.

5. Decision Engine

   * Produces:

     * supported
     * contradicted
     * not_enough_information

## Evaluation Dataset

Dataset Used:

* dataset/sample_claims.csv

Number of sample cases:

* 20

## Model Configuration

Model:

* Gemini 2.5 Flash

Image Inputs:

* Local image files referenced in CSV datasets

## Operational Analysis

### Approximate Model Calls

For each claim:

* 1 Claim Analyzer call
* 1 to 3 Image Analyzer calls

Estimated:

* Sample dataset (20 claims):

  * approximately 40–80 model calls

* Test dataset (44 claims):

  * approximately 88–176 model calls

### Images Processed

* Sample dataset:

  * approximately 20–40 images

* Test dataset:

  * approximately 44–100 images

### Token Usage

Approximate:

* Claim Analyzer:

  * 300–600 input tokens
  * 50–150 output tokens

* Image Analyzer:

  * image input + 200–400 prompt tokens
  * 50–150 output tokens

### Runtime

Observed runtime depends on API limits.

Estimated:

* 20 sample claims:

  * 5–15 minutes

* 44 test claims:

  * 10–30 minutes

### Rate Limits

Gemini free-tier limits were encountered:

* Requests per minute limits
* Daily quota limits

Mitigations:

* Retry logic
* Graceful fallback handling
* Request throttling using sleep intervals

### Cost Estimate

Development used Gemini free-tier APIs.

Expected production cost depends on:

* total claims
* total images
* selected Gemini pricing tier

### Failure Handling

If model responses cannot be obtained:

* retries are attempted
* fallback values are generated
* pipeline continues without crashing

## Final Notes

The solution avoids hardcoded labels and evaluates each claim dynamically using image evidence, claim conversations, and user history.
