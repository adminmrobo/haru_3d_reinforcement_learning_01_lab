"""캐릭터 팩(adminmrobo/fruitfly-lab-expressions)을 옆 폴더에 받아 두고 실행 → data/sprites.json
말풍선 얼굴(176px WebP): 하루 8장 + 초파리 8장 + 주판봇 7장 + 박사 2장.
만화·축 끝 얼굴(96px): 하루 · 초파리 · 주판봇 · 미공개 식구 X1 · X2 · X3(실루엣).
그림은 캐릭터 팩 그대로 쓴다(직접 그리거나 생성한 그림 없음)."""
from PIL import Image
import base64, io, json

SRC = "../fruitfly-lab-expressions/images/"
M = {
    # 하루 (지침서 5.2 짝)
    "neutral": "haru/E07_explaining", "happy": "haru/E01_joy", "point": "haru/E08_guiding",
    "surprise": "haru/E04_surprise", "think": "haru/E09_thinking", "cheer": "haru/E12_cheering",
    "wink": "haru/E10_confirming", "sparkle": "haru/E19_sparkle_eyes",
    # 초파리 연구원 ('의심' 담당)
    "fly_neutral": "fruitfly/E07_explaining", "fly_think": "fruitfly/E09_thinking", "fly_surprise": "fruitfly/E04_surprise",
    "fly_point": "fruitfly/E08_guiding", "fly_proud": "fruitfly/E16_proud", "fly_happy": "fruitfly/E01_joy",
    "fly_sweat": "fruitfly/E20_sweat_drop", "fly_sparkle": "fruitfly/E19_sparkle_eyes",
    # 주판봇 ('확신' 담당)
    "jup_neutral": "jupanbot/E07_explaining", "jup_point": "jupanbot/E08_guiding", "jup_proud": "jupanbot/E16_proud",
    "jup_sparkle": "jupanbot/E19_sparkle_eyes", "jup_sweat": "jupanbot/E20_sweat_drop", "jup_happy": "jupanbot/E01_joy",
    "jup_think": "jupanbot/E09_thinking",
    # 박사 (만화 1장 출제자)
    "doc_neutral": "doctor/E07_explaining", "doc_wink": "doctor/E10_confirming",
}
FACE = {"f_haru": "haru/E01_joy", "f_fly": "fruitfly/E13_neutral", "f_jup": "jupanbot/E13_neutral",
        "f_doc": "doctor/E13_neutral", "f_x1": "x1/E13_neutral", "f_x2": "x2/E13_neutral", "f_x3": "x3/E13_neutral"}
out, tot = {}, 0
def put(k, f, n, crop):
    global tot
    im = Image.open(SRC + f + ".png").convert("RGBA")
    if crop:                                          # 얼굴 쪽만 정사각형으로
        w, h = im.size; s = min(w, h); im = im.crop(((w - s) // 2, 0, (w - s) // 2 + s, s))
    bg = Image.new("RGBA", im.size, (212, 212, 214, 255)); bg.alpha_composite(im)
    img = bg.convert("RGB").resize((n, n), Image.LANCZOS)
    b = io.BytesIO(); img.save(b, "WEBP", quality=72, method=6)
    out[k] = "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode(); tot += len(b.getvalue())
for k, f in M.items(): put(k, f, 176, False)
for k, f in FACE.items(): put(k, f, 96, True)
json.dump(out, open("data/sprites.json", "w")); print("sprites", len(out), tot, "bytes")
