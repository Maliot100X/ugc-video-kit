# Source: https://iosur.com/en/posts/ai-video-transition-prompts/
# Saved: 2026-12-07

[Skip to content](https://iosur.com/en/posts/ai-video-transition-prompts/#main)

In this guide![Illustrative scene for AI video transition prompts: occlusion, whip pan, match cut and start–end frames](https://iosur.com/images/rainy-street.webp)AI-generated illustration

## 01The short answer: how to prompt an AI video transition

Do not expect most transitions from a single prompt. Split the transition into the end of one clip and the start of the next, and give both clips something in common at the cut: the same object covering the lens, the same whip direction, the same shape or the same movement. Then join them in your editor.

Start–end frame transitions are the exception: you supply the first and last images and the model fills in the change. Use the table to choose a method.

| Transition | What links the clips | Where to cut | How to generate |
| --- | --- | --- | --- |
| Occlusion | A foreground object covers the frame | The fully covered frame | Two clips joined in the edit |
| Whip pan | Motion blur from a fast pan | The blurriest frames | Two clips, same direction |
| Quick step | A fast step or spin by the person | When the body covers the lens | Two clips, or start–end frames |
| Match cut | Matching shape and position | A still frame, hard cut | Multi-shot or two clips |
| Start–end frames | The model fills the change between two images | No cut; one continuous clip | Start–end frames or keyframes |

The short answer: how to prompt an AI video transition

## 02Which Kling, Jimeng and Vidu features suit transitions

All three offer image-to-video with first and last frame uploads. They differ in multi-shot and reference features. The table follows each vendor’s public information as of October 2026; feature names change between versions, so check your current interface.

- If both clips need the same person or product, fix the reference first, then write the transition.
- Multi-shot handles cuts; start–end frames handle continuous change.
- Occlusion and whip-pan cuts need precise timing, which is easier to control in an editor.

| Tool | Useful features | Best suited to |
| --- | --- | --- |
| Kling | Start–end frames; 3.0 multi-shot with up to 6 shots in 3–15 seconds; 4.0 multiple keyframes (rolling out in October) | Match cuts as a written hard cut in multi-shot; start–end and quick-step transitions with frames or keyframes |
| Jimeng | Start–end frames; Seedance 2.5 with up to 30 seconds and many reference inputs | Start–end transitions and toy-car-to-real-car shots; references keep a person consistent across clips |
| Vidu | Start–end frames; reference-to-video for reusing characters, props and settings | Quick-step outfit changes and occlusion transitions that keep the same person |

Which Kling, Jimeng and Vidu features suit transitions

## 03Occlusion transition: cover the frame, then switch

Something passes close to the lens and covers the frame completely at the end of the first clip. The second clip starts fully covered by the same kind of object, which then moves away to reveal a new scene. Keep the colour and direction of the object consistent, and state that the first clip ends fully covered and the second begins fully covered.

Show 2 copyable promptsCollapse 2 copyable prompts

### Occlusion · first clip

Example promptCopy example

Locked medium shot of a quiet street in daylight. A person in a dark coat passes close in front of the lens from the left until the dark fabric covers the whole frame, ending at the moment of full occlusion. Natural light; the camera position does not change.

[Make it yours: Sliding past a foreground rock face to reveal a bay](https://iosur.com/en/templates/cliff-reveal/)

### Occlusion · second clip

Example promptCopy example

The frame begins fully covered by dark fabric, which moves away to the right to reveal the same street at night with streetlights and shop lights on. Locked medium shot; the fabric moves away at a steady pace.

## 04Whip pan: switch scenes inside the blur

The camera suddenly pans fast enough to smear the image. The first clip ends in the blur and the second begins in blur moving the same way before settling. Describe the visible effect — direction, sudden speed and horizontal blur — rather than relying on the term alone.

Show 2 copyable promptsCollapse 2 copyable prompts

### Whip pan · first clip

Example promptCopy example

A person reads by a café window in a locked medium shot for about two seconds, then the camera suddenly whips to the right, creating strong horizontal motion blur and ending in a smear of warm light.

### Whip pan · second clip

Example promptCopy example

The frame begins in strong rightward horizontal motion blur. The camera keeps panning right, slows and settles on a medium shot of a person standing on a seaside boardwalk in daylight, then holds still.

## 05Quick-step transition: a fast step or spin into a new look

The person steps quickly toward the lens or spins on the spot. At the fastest moment the body covers most of the frame; after the cut, the same person continues the movement in a new outfit or place. Generate two clips and use a character reference for the second, or try start–end frames with a half spin, checking the face frame by frame.

Show 2 copyable promptsCollapse 2 copyable prompts

### Quick step · first clip

Example promptCopy example

Full-body medium shot of a short-haired person in a white shirt facing the camera against a pale wall. They step quickly toward the lens and begin turning left; the body fills most of the frame with motion blur, ending halfway through the turn. Locked camera, natural light.

### Quick step · second clip

Example promptCopy example

The person in the reference, with the same face and hairstyle, wears a black blazer. The clip begins halfway through a blurred left turn; they complete the turn and stand facing the camera on a city rooftop at night. Locked full-body medium shot, continuous movement.

## 06Match cuts, including the toy-car-to-real-car shot

Two frames share a shape, position and size — a cup rim and a full moon, a model car in a hand and a real car on a road — and a hard cut links them. For a toy car, either match-cut a close-up of the model to the same angle of a real car, or use start–end frames and let the model push in until the car reaches full size. Check bodywork and badges frame by frame before any commercial use.

Show 2 copyable promptsCollapse 2 copyable prompts

### Toy car · match cut

Example promptCopy example

Shot 1: a palm holds a red sports car model, nose pointing right, centred and about half the frame width, pale background, locked close-up, about two seconds. Hard cut. Shot 2: the same red sports car parked on a mountain road, nose pointing right, matching the position and size of shot 1, locked camera, evening light, about three seconds.

[Make it yours: A match-cut transition from a coffee cup to a full moon](https://iosur.com/en/templates/match-cut-transition/)

### Toy car · start–end frames

Example promptCopy example

The red sports car model held in the first frame keeps its colour and shape. The camera slowly pushes toward the car as the hand and background leave the frame, and the car becomes full size on the mountain road in the last frame. The camera faces forward throughout with smooth, continuous change and no rotation.

## 07Start–end frame transitions: describe what happens in between

The two images already define where the shot starts and ends, so the prompt should describe the process: camera movement, how the subject changes and the pace. Repeating the content of both images can make the model hesitate between them. Smaller differences give smoother results; for large jumps, add an intermediate image and work in two parts, or use Kling 4.0 keyframes and change only what must change at each one.

Show 2 copyable promptsCollapse 2 copyable prompts

### Start–end · changing season

Example promptCopy example

The same tree and lawn stay in place in a locked wide shot. Leaves change gradually from the fresh green of the first frame to the gold of the last, fallen leaves gather on the ground and the light moves from early morning to warm evening. Even, continuous change with no cut.

[Make it yours: A pull-back reveal from a tent close-up to the whole valley](https://iosur.com/en/templates/pull-back-reveal/)

### Start–end · through a window

Example promptCopy example

The camera moves slowly forward from outside the window in the first frame, passes through the open window and stops on the desk close-up of the last frame. It faces forward throughout at a steady speed, without rotating, rising or falling.

## 08Why transitions fail and how to fix them in the edit

If each clip looks fine but they do not join well, the fix is usually in the edit rather than another generation.

| What you see | Likely cause | Prompt change | Edit fix |
| --- | --- | --- | --- |
| One object melts into another | “Becomes” or “transforms into” asks for a morph | Write two shots with a hard cut, or generate separately | Hard cut on the frames whose shapes match best |
| The occlusion does not fill the frame | The object is too far away or the clip ends too early | Ask for a close pass and an ending at full occlusion | Add 2–4 frames of black or a short dissolve |
| The whip pan is just a pan | Only the term was written | Describe a sudden fast pan and strong horizontal blur | Add directional motion blur around the cut |
| The face changes after a quick step | No character reference, or too large a turn | Add a reference and reduce the turn to half a spin | Cut earlier, while the body covers the face |
| Start–end clips wander between frames | Very different images or a prompt repeating both frames | Describe only the process and add an intermediate image | Trim the middle and speed it up if needed |

Why transitions fail and how to fix them in the edit

## 09FAQ

Common questions before building a transition.

- Can one prompt generate a video with a transition? You can try; Kling 3.0 multi-shot can place a hard cut in one generation. Occlusion and whip pans still tend to be easier to control as two clips.
- How long should each clip be? Start with 3–5 seconds each and check the frames near the cut; the cut only needs a second or two on either side.
- Chinese or English prompts? Use the language you can revise precisely, and keep inputs and settings fixed when comparing.
- No desktop editing software? A phone editing app can handle hard cuts, black frames and dissolves.

## Official guides and documentation

Check your tool’s current documentation for supported actions and settings. Use the examples to revise your wording, then inspect the generated footage.

1. [Kling VIDEO 3.0 model user guide (official)](https://kling.ai/quickstart/klingai-video-3-model-user-guide)
2. [Kling 3.0 multi-shot guide (official)](https://kling.ai/blog/kling-video-3-multi-shot-guide)
3. [Kling 4.0 multiple keyframes guide (official)](https://kling.ai/blog/kling-4-multiple-keyframes-guide)
4. [Jimeng AI (official site)](https://jimeng.jianying.com/ai-tool/home)
5. [Vidu (official site)](https://www.vidu.com/)

## Put it into practice

[![A match-cut transition from a coffee cup to a full moon](https://iosur.com/images/match-cut-transition.svg)](https://iosur.com/en/templates/match-cut-transition/)

Scene illustration

### [A match-cut transition from a coffee cup to a full moon](https://iosur.com/en/templates/match-cut-transition/)

[Use template](https://iosur.com/en/templates/match-cut-transition/)

[![Sliding past a foreground rock face to reveal a bay](https://iosur.com/images/travel-coast.svg)](https://iosur.com/en/templates/cliff-reveal/)

Scene illustration

### [Sliding past a foreground rock face to reveal a bay](https://iosur.com/en/templates/cliff-reveal/)

[Use template](https://iosur.com/en/templates/cliff-reveal/)

[![A pull-back reveal from a tent close-up to the whole valley](https://iosur.com/images/pull-back-reveal.svg)](https://iosur.com/en/templates/pull-back-reveal/)

Scene illustration

### [A pull-back reveal from a tent close-up to the whole valley](https://iosur.com/en/templates/pull-back-reveal/)

[Use template](https://iosur.com/en/templates/pull-back-reveal/)

## Explore the next question

- [**30 AI video prompts to copy: scenes, camera moves and writing tips**](https://iosur.com/en/posts/ai-video-prompts/)
How to write AI video prompts: 30 copy-ready templates for camera moves, products, people, styles, transitions, nature, food and social video, plus how image-to-video differs from text-to-video and how to revise a result.

- [**How to write Kling AI prompts: Kling 3.0 and 4.0 structure, dialogue and multi-shot**](https://iosur.com/en/posts/kling-prompt-guide/)
A guide to Kling’s official prompt structure: subject, action, setting, camera, lighting, pacing and sound; how to format dialogue and voiceover; and how to plan multi-shot clips and Kling 4.0 keyframes.

- [**Kling 3.0 Multi-Shot: Storyboards, Camera Moves and Fixes**](https://iosur.com/en/posts/kling-3-multi-shot-guide/)
Give each shot one job and distinguish subject motion from camera movement. Includes a three-shot plan, a product prompt and a practical checklist for cuts, continuity and dialogue.
