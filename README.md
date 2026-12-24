# Warm Editorial · Event hire product photography

An eight-frame photography skill for Sydney Event Hire and its related catalogues. The sequence takes a customer from recognising an item to judging its construction, picturing the occasion and checking its size.

![Ivory pedestal: recognition, depth, construction, scale, outdoor wide, outdoor close, detail and clean dimension base](assets/stand.png)

**Read left to right.** Above: 01 primary, 02 second angle, 03 inspection, 04 touch. Below: 05 outdoor wide, 06 outdoor close, 07 material, 08 clean base before the measurement overlay.

[Start with the skill](SKILL.md) · [Read the 24 shot examples](references/shot-cards.md) · [Direct a marquee](references/marquees.md) · [Change models and check a batch](references/batches.md) · [Build the dimension view](references/dimensions.md)

## Use it

Clone this repository as `.agents/skills/sehc-product-imagery` inside the project where you want to use it. Keep the folders together. In a compatible agent, try:

> Use $sehc-product-imagery to assess these front, reverse and close-up stock photos. Give me the locked identity, eight individual shot briefs and the shots that need more evidence. Do not generate yet.

> Use $sehc-product-imagery to reshoot 06 only. Keep the same chair and garden as 05 but put the camera among the chairs. Keep the approved frames unchanged.

> Use $sehc-product-imagery to review this batch against the supplied variant. Return frame-specific corrections and flag any measurement or permission gaps.

For other models, supply the common photographic brief plus **one** numbered shot and the actual authorised stock references. No particular generation service is required. The optional [file checker](scripts/check_set.py) needs Python and Pillow.

## A structure is a different problem

![Clear cover and black frame study, from the entrance to the membrane edge](assets/marquee.png)

A long marquee can continue out of frame. Its dimensions cannot be inferred from a crop. [The marquee walkthrough](references/marquees.md) explains which shots can be shared between lengths and how to spot inconsistent bay counts.

Both boards are original AI-generated teaching examples, not stock records or examples of approved installations. They demonstrate direction and review, not product accuracy. [Board creation prompts](references/board-prompts.md) are separate from the one-image production workflow.
