
# Arabic Clickbait Detector - Labeling Guide

## Objective
Classify Arabic YouTube video titles into Clickbait, Normal, or Uncertain.

## 1. Clickbait (1)
A title is Clickbait when its overall wording uses sensationalism,
exaggeration, misleading framing, or curiosity gaps to attract clicks.

Common indicators:
- Hiding essential information to create curiosity.
- Strong exaggeration or dramatic claims.
- Misleading or sensational framing.
- Dramatic openings that dominate the title's overall message.

## 2. Normal (0)
A title is Normal when it describes the video content clearly
without significant misleading or manipulative framing.

Examples:
- Informative and descriptive titles.
- Attractive titles that accurately describe the content.
- Lists, tutorials, reviews, and explanations with clear topics.

## 3. Uncertain (U)
Use Uncertain when the title alone does not provide enough evidence
for a reliable classification.

Examples:
- Extremely vague titles.
- Titles requiring external context to determine their meaning.
- Ambiguous cases where neither label is sufficiently supported.

## Important Rules
- Judge the overall title, not individual keywords.
- Exaggeration and sensational openings can indicate Clickbait
  even when the topic is mentioned later.
- Do not classify every attractive or emotional title as Clickbait.
- Do not assume that a claim is false without evidence.
- Do not use the video category or channel name to determine the label.
- When evidence is insufficient, use Uncertain.


- A title can be Clickbait even when its topic is clearly mentioned.
- Fear-based health claims, exaggerated warnings, and unrealistic quick-result promises can indicate Clickbait.
- Dramatic questions that strongly suggest controversy or shocking revelations can indicate Clickbait.
- Do not classify ordinary questions as Clickbait without additional sensational framing.
- Evaluate the emotional framing and persuasive language, not just the informational content.

## Output Labels
- Clickbait = 1
- Normal = 0
- Uncertain = U


## When to Use Uncertain (U)

- Uncertain is a valid and important label, not a label to avoid.
- Do not force a Clickbait or Normal decision when the evidence is insufficient.
- Use Uncertain when a title is vague or suggestive but has no clear sensationalism, exaggeration, misleading framing, or curiosity gap.
- A question alone does not make a title Clickbait.
- An unusual phrase alone does not make a title Clickbait.
- Do not interpret every ambiguous title as Clickbait just because it sounds interesting.
- If the title could reasonably be either Clickbait or Normal and the wording does not provide enough evidence, choose Uncertain.
- Use Clickbait or Normal only when the title provides sufficient evidence for that decision.

Examples:
- "شو ممكن يعمل الخبز بمنطقة البطن والخصر؟" -> Uncertain
- "توقعوا نتيجة المباراة" -> Normal
- "جسمك في خطر! تخلص من المشكلة في يوم واحد" -> Clickbait
