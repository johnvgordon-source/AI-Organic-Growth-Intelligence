# Organic discovery measurement and QA reporting

**Portfolio project by John Gordon | Expat Choice / AI-enabled commercial strategy**

## Status
Reporting approach and scheduled review specifications; sample uses synthetic data, no analytics access or uplift claim.

This public reference is a newly prepared, simplified example of the approach. It is not copied from a private production repository and does not establish a historical deployment or commercial outcome. Example records are fictional.

## Business purpose
Turn reporting into prioritised decisions rather than vanity metrics.

## Reference architecture
```mermaid
flowchart TD
    S0["Authorised aggregate exports"] --> S1
    S1["validation"] --> S2
    S2["period comparison"] --> S3
    S3["anomaly review"] --> S4
    S4["documented recommendation"]
```

## Workflow and practical example
Authorised aggregate exports, validation, period comparison, anomaly review, documented recommendation.

Run the dependency-free Python example:
```sh
python3 demo.py
```
Compute click-through rate and changes while handling absent or zero denominators. The script includes basic assertions using synthetic records and has no network or account dependencies.

## Measurement
Track clicks, impressions, CTR and engagement by comparable period; distinguish observed changes from explanations.

## Next milestone
Use authorised aggregate GA4 and Search Console exports and validate date ranges.

## Privacy and ownership
No credentials, customer records, private prompts, production configuration or proprietary scoring rules are included. This is public-facing portfolio documentation; no licence to private intellectual property is granted.

## Related professional work
- [Expat Choice](https://www.expatchoice.asia/)
- [Authority Hub Partnerships](https://www.expatchoice.asia/lifestyle/news/authorityhubpartnerships)

The linked public material is provided for context; this example is not evidence that the code runs on the live website.

## Explore the complete portfolio

[Explore John Gordon’s 22-project portfolio map ↗](PORTFOLIO.md)
