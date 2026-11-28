# 하루 실험실 캐릭터 정본 (새 대화방용)

## 공통 꼬리 (모든 프롬프트 뒤에 그대로 붙이기)
16-bit SNES-era RPG pixel art, crisp hard pixel edges, limited palette, clean dark outlines, soft dithering, no anti-aliasing blur, no text, no letters, no numbers, no logos, no watermark. 16:9.
Characters (keep exactly):
- HARU: young woman lab assistant, long straight pink hair with navy-blue streaks, two hair buns on top, one ahoge strand, big blue eyes, lavender hoodie under a white lab coat.
- FRUIT FLY RESEARCHER: anthropomorphic fruit fly, big red compound eyes, blue-and-gold helmet, two pink and blue curly antenna cables, translucent wings, black body in a white lab coat.
- JUPANBOT: boxy beige retro robot, CRT monitor head with a green screen showing a simple pixel face, short thin antenna with a small dark-brown tip, gray segmented arms, tank treads, holding a wooden abacus.
- DOCTOR: middle-aged man, spiky black hair with one white streak at the front and a short low ponytail, thick dark eyebrows, teal rectangular glasses, calm smile, black vest and dark tie under a white lab coat.

## 파일 안내
- ref_haru.png = 하루 / ref_fruitfly.png = 초파리 연구원 / ref_jupanbot_v2.png = 주판봇
- ref_doctor.png = 박사 / ref_sia.png = 시아 / ref_moa.png = 모아
- 새 캐릭터를 만들 때: gsk image_generation "<묘사>" -m gpt-image-2 -r 16:9 -o <이름>.png -i <참조들>
- 새 캐릭터 정본 설명도 이 파일에 같은 형식으로 추가해 두면 다음 대화방에서 재사용 가능

## 교정 이력 (재발 방지)
- 무섭지 않게 — 밝고 귀여운 분위기 필수
- 캐릭터는 전신 프레임 필수 (하반신 잘림 금지)
- 축에 X·Y·Z 글자 라벨 금지
- "박사는 정확히 1명"처럼 수량을 명시하면 교정 효과 큼
- 표지에 참조 6장을 모두 올리면 단체 초상화가 되는 경향 → 장면 묘사를 맨 앞에 두고 참조는 필요한 4명으로 제한
