#!/usr/bin/env python3
"""ai-1000-hours · 4-locale teardown page builder.

Run: python3 scripts/build.py
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OWNER = "dogebi"
SLUG = "ai-1000-hours"
VIDEO_ID = "tTcrUn70fqU"
DATE = "2026.12.26"
CHANNEL = "Jay Choi | 인디해커 라이프"
VIDEO_TITLE = "AI 1000시간 쓰고 깨달은 단 한 가지"
PUBLISHED = "2026.12.26"
DURATION = "8:41"
LANGS = ["ko", "en", "zh", "ja"]
LANG_LABEL = {"ko": "KO", "en": "EN", "zh": "中文", "ja": "日本語"}


def e(s):
    return html.escape(str(s), quote=False)


T = {}

T["ko"] = {
    "topbar": f"영상 해부 노트 / {DATE}",
    "kicker": "영상 해부 · 연말 에세이 · AI 시대의 방향",
    "h1a": "AI 1000시간을 쓰고",
    "h1b": "깨달은 단 한 가지 —",
    "h1em": "속도가 아니라, 내가 원하는 것",
    "lede": "구독해라·설치해라 같은 사용법이 아니라, 2027년을 앞둔 시점에서 AI가 세상을 어디로 끌고 가는지 그리고 그 안에서 나는 무엇을 해야 하는지를 다룬 연말 에세이다. 화자는 인디 개발자(Jay Choi)다. ‘속도’, ‘돈과 노동’, ‘그래서 진짜 중요한 것’, ‘내 삶의 목적’ 네 챕터를 지나며 같은 질문으로 모인다 — 지능과 노동을 돈으로 살 수 있게 된 뒤 남는 질문은 “그걸로 뭘 하냐” 하나이고, 그 답은 다른 사람도 AI도 아닌 나에게서 나온다는 것.",
    "meta_pub": "공개",
    "meta_dur": "길이",
    "meta_sub": "주제",
    "meta_subv": "속도 · 돈과 노동 · 목적 · 의지",
    "toc_title": "목차",
    "toc": [
        ("s1", "한눈에"), ("s2", "속도"), ("s3", "돈과 노동"), ("s4", "그래서 진짜 중요한 것"),
        ("s5", "내 삶의 목적"), ("s6", "화면과 연출"), ("s7", "읽는 법과 한계"), ("s8", "원문과 출처"),
    ],
    "kpis": [
        ("8:41", "길이"), ("5", "설명란 챕터"), ("1% / 99%", "같은 시간, 다른 시간"),
        ("8", "자막 문단"), ("6,264", "조회수 · 수집 시점"),
    ],
    "chapters": [
        ("0:00", "인트로"), ("0:41", "1. 속도"), ("2:15", "2. 돈과 노동"),
        ("3:23", "3. 그래서 진짜 중요한 것"), ("5:46", "4. 내 삶의 목적"),
    ],
    "s1_t": "한눈에",
    "s1_p": "이 영상은 “AI 잘 쓰는 법”이 아니라 AI 시대의 방향을 다루는 연말 에세이다. 화자는 AI 서비스를 만드는 인디 개발자로, 첫 문장에서 사용법 위주의 콘텐츠를 걷어낸다 — 기술 격차를 벌리기에는 이미 시기적으로 맞지 않는다는 판단이다. 그러고는 AI 발전 속도, 돈이 노동으로 바뀌는 구조, 재귀적 자기 개선(RSI), 그리고 개인의 목적과 정체성으로 논의를 옮긴다. 마지막에 남기는 것은 새해 전에 ‘나는 무엇을 원하는지’ 시간을 내어 생각해 보라는 부탁이다.",
    "s1_small": "이 노트의 수치 중 영상 인용은 ‘영상 주장’으로 표시했다. 자동 분해 수치는 자동 분석 결과이며 참고용이다.",
    "chap_h": "챕터 (설명란 기준)",
    "s2_t": "속도 — 같은 시간을 살면서 다른 시간에 산다",
    "s2_p1": "화자는 AI 발전 속도가 “말도 안 되게 빠르다”고 말한다. 클로드 오퍼스 4.5가 나온 게 딱 1년 전이고, 그 뒤로 오퍼스 4.6부터 미토스, 페이블, 오퍼스 5.5까지 거의 매달 새 모델이 나왔으며, 그때마다 할 수 있는 일이 한 단계씩 바뀌었다는 것이다. 요즘 1년이 예전의 2~3년처럼 지나가고, 지난달에는 리만 가설이 풀리기도 했다는 언급도 나온다(모두 화자의 말로, 이 페이지는 독립 검증하지 않았다).",
    "s2_p2": "그러면서 “이상하지 않나요”라고 묻는다. AI로 조 단위 매출을 만드는 회사가 나오고 누군가는 인생이 바뀌는데, 정작 주변은 별로 달라진 게 없다는 것이다. 화자의 설명은 이렇다 — AI 능력은 기하급수적으로 크는데, 일반인이 그걸 ‘알게 되는 속도’는 훨씬 뒤이고 ‘실제로 쓰는 속도’는 그보다 더 느리다. 그래서 같은 시간을 살면서도 서로 다른 시간에 산다. 연구소 안의 극소수는 이미 미래를 살고, AI를 깊게 쓰는 1%는 오늘을 살고, 나머지 99%는 1~2년 전 세상에 산다. 이 99%가 AI를 안 쓰는 사람이 아니라는 점이 화자의 강조점이다 — 챗GPT나 클로드에 질문해 본 사람들이 여기 들어간다.",
    "s2_cap_a": "영상 주장을 정리한 타임라인 (SVG 재구성) — 모델 이름과 시점은 영상의 표현 그대로이며 독립 검증하지 않았다.",
    "s2_cap_b": "‘1%와 99%’ 도식 (SVG 재구성) — 오른쪽 10×10 칸 중 한 칸이 1%. 나머지 99%는 AI를 안 쓰는 사람이 아니라 ‘얕게 써 본’ 사람이라는 것이 영상의 요지다.",
    "s2_note": "화자는 사람이 변화를 싫어하는 이유도 든다 — 맡기는 것보다 내가 직접 하는 게 더 빠를 것 같고, 어차피 맡겨봤자 결과가 마음에 안 들 것 같다는 것.",
    "s3_t": "돈과 노동 — 돈을 넣으면 노동이 나온다",
    "s3_p1": "화자는 “사실상 지금은 처음으로 돈이 곧바로 노동으로 바뀌고 있는 시기”라고 말한다. 지금까지는 돈으로 일을 시키려면 사람을 뽑고 가르치고 손에 익을 때까지 기다려야 했지만, 이제는 돈을 넣으면 토큰이 되고, 토큰은 곧 지능이고, 그 지능이 바로 노동으로 바뀐다는 것이다.",
    "s3_quote": "“돈을 넣으면 토큰이 되고, 토큰은 곧 지능이고, 그 지능이 바로 노동으로 바뀐다.”",
    "s3_p2": "여기까지만 들으면 돈 많은 사람이 다 이기는 것 아니냐는 반문이 나올 수 있는데, 화자는 반대로 본다 — 작게 보면 예전엔 여럿이서 하던 일을 이제 혼자서도 할 수 있다. 많은 회사가 사라지고 있지만 동시에 그보다 더 많은 회사가 새로 생기고 있으며, 개인이 폭발적인 성과를 낼 수 있는 시기라는 것이다. 그래서 지금 하는 일의 흐름을 한번 진지하게 돌아보라고 권한다.",
    "s3_cap": "옛 사슬과 새 사슬 비교 (SVG 재구성). 위쪽은 사람을 뽑아 손에 익을 때까지 기다리는 사슬, 아래쪽은 돈 → 토큰 → 지능 → 노동 사슬이다.",
    "s4_t": "그래서 진짜 중요한 것 — 질문이 바뀐다",
    "s4_p1": "“이미 늦은 걸까요?”라는 질문에 화자는 반대라고 답한다. 아직 대부분이 1~2년 전에 살고 있다는 건 지금 넘어가도 여전히 앞쪽이라는 뜻이고, 진입장벽은 점점 낮아지며 기회는 모두에게 열려 있다는 것이다. 리만 가설이 풀린 뒤로 AI가 어디까지 갈지에 이견을 갖는 사람은 거의 없고, AI가 거의 모든 분야에서 인간을 넘어선다는 것은 어쩌면 자명한 사실이며, AI 연구도 예외가 아니다 — 모델이 다음 모델을 만드는 일이 점점 늘고 있고, 이를 RSI(재귀적 자기 개선)라 부른다. 아직은 약한 단계지만 이 흐름이 돌기 시작하면 AGI를 넘어 초지능까지는 금방일 수 있다는 것이 화자의 전망이다.",
    "s4_p2": "그래서 화자는 역설적으로, 지금 우리가 어떤 미래를 원하는지 그리고 내가 진짜 하고 싶은 게 뭔지 깊게 보는 일이 그 어느 때보다 중요해졌다고 강조한다. 돈만 내면 누구나 지능과 노동을 살 수 있게 됐다면 남는 질문은 “그걸로 뭘 하냐” 하나라는 것이다.",
    "s4_p3": "또 하나 많은 사람이 놓치는 것으로 ‘AI에게도 취향이 있다’는 점을 든다. 예를 들어 AI에게 데이터베이스를 고르라고 하면 클로드 코드는 네온을 더 많이 고르고 코덱스는 수파베이스를 더 많이 선택하는 경향이 있다는 것이다. 내 취향 없이 AI와 이야기하다 보면 결국 AI가 옳은 쪽으로 가게 되고, 모두가 같은 AI를 쓰니 모두가 같은 방향으로 갈 수 있다. 그래서 “단순히 많이 쓴다고 좋은 게 아니라, 결국 차이를 만드는 건 자기가 뭘 원하는지 아는 것”이라는 결론으로 이어진다.",
    "s4_cap_a": "RSI 루프 도식 (SVG 재구성). 화자는 ‘아직 약한 단계’라고 말하면서 AGI·초지능은 전망에 불과하다는 점을 분명히 한다.",
    "s4_cap_b": "AI 취향 예시 (SVG 재구성) — 화자가 든 예: 데이터베이스 선택에서 클로드 코드는 네온, 코덱스는 수파베이스. 영상의 인상에 대한 진술이며 실측 비교가 아니다.",
    "s5_t": "내 삶의 목적 — why는 아무도 대신 답할 수 없다",
    "s5_p1": "화자는 미래는 어차피 아무도 예측할 수 없다고 말한다. 자기 이야기도 상당수는 틀릴 수 있고, 불과 1년 전만 해도 지금의 속도를 예측한 사람은 거의 없었다. 그래서 미래를 생각하기보다 훨씬 작고 개인적인 질문에서 시작해야 한다 — 나는 뭘 위해서 돈을 버는지, 나는 어떤 목적으로 AI를 사용하는지. 돈도 AI도 내가 원하는 삶을 내가 선택하기 위해 사용하는 것이고, 언제나 가장 중요한 건 다른 사람도 AI도 아니라 나 자신이라는 것이다.",
    "s5_quote": "“어떻게 할지는 AI가 얼마든지 답해 주지만, 왜 해야 하는지는 누구도 대신 답해 줄 수 없다.”",
    "s5_p2": "원하는 걸 찾는 방법으로는 ‘모든 행동에는 목적이 있다’, ‘진짜 변화는 목표 자체를 바꾸는 데서 시작한다’를 들고, 한 번 “나는 이런 사람”이라고 정하면 정체성이 흔들릴 때 화가 나거나 피하게 된다고 말한다. AI로 넘어가지 못하는 것도 “나 원래 기술과 안 맞는 사람” 같은 정체성 때문일 수 있다. 그래도 목표를 정하는 것만큼은 절대 AI에 맡기면 안 된다고 강조한다 — AI에 물으면 내 답이 아니라 AI가 고른 답이 나오기 때문이다. 한 번에 답이 안 나와도 괜찮고 오히려 더 오래 붙잡고 있을수록 나에 대해 더 많이 알게 된다며, 철학·인문학이 다시 주목받는 이유도 같은 맥락이라고 본다.",
    "s5_p3": "화자가 꼽는 AI와 인간의 가장 큰 차이는 의지다. AI는 시키면 뭐든 해내지만 스스로 뭔가를 해내고 싶어 하지는 않다. 사람은 언젠가 끝나는 유한한 삶을 살고, 그렇기 때문에 마음 한편에 불씨 같은 의지를 품고 산다. 그래서 꼭 이루어야만 하는 목적과 목표를 가질 수 있다는 것이다. 목적이 분명해지면 그 안의 세세한 일들을 AI에게 맡기고 자동화하는 건 오히려 간단하다 — 방법은 이미 AI가 전부 알고 있으니까.",
    "s5_p4": "마지막에는 이렇게 빨리 변하는 것을 위험으로만 받아들이지 말자고 말한다. 준비가 돼 있다면 위험이 아니라 기회가 엄청 빠르게, 엄청 많이 오는 것이기 때문이다. 그리고 새해가 오기 전에 꼭 한 번 ‘나는 무엇을 원하는지’ 시간을 내서 생각해 보고, 괜찮다면 댓글로도 공유해 달라고 부탁한다.",
    "s5_cap_a": "WHY와 HOW (SVG 재구성) — 왜 하는가와 의지는 사람 쪽에, 어떻게 하는가는 AI 쪽에 남는다는 도식.",
    "s5_cap_b": "목적이 분명해진 뒤의 흐름 (SVG 재구성) — 목적 → 세부 일 위임 → 자동화. 화자는 ‘방법은 이미 AI가 안다’고 말한다.",
    "s6_t": "화면과 연출",
    "s6_p1": "영상은 어두운 격자 배경 위에 오렌지·화이트 픽셀 블록 캐릭터와 타이포그래피를 얹는 모션그래픽이다. 화면 속 사진·도표·화면 캡처는 모두 SVG로 다시 그려 이 노트에 실었다.",
    "s6_cap": "영상의 모션그래픽 모티프(픽셀 블록과 오렌지 필드)를 SVG 블록으로 재구성한 것. 영상 프레임이나 인물 사진은 쓰지 않았다.",
    "s6_p2": "아래 표는 자동 분해 결과다. 분류(코드 렌더·3D·실사 비율)는 자동 분류이며 참고용이다.",
    "s6_note": "자동 분해는 OCR·포장 단계를 건너뛰고 실행한 결과이며, 자막 수치는 플랫폼 자동 자막 기준이다.",
    "s7_t": "읽는 법과 한계",
    "s7_p": "이 영상에는 검증이 필요한 주장이 섞여 있다. 아래 표는 영상이 말한 내용과 이 페이지가 확인한 범위를 정리한 것이다. 이 페이지는 화자의 주장을 그대로 옮겼을 뿐, 사실 여부를 독립 검증하지 않았다.",
    "s7_th": ["영상의 말", "이 페이지의 처리"],
    "s7_rows": [
        ("클로드 오퍼스 4.5가 1년 전, 그 뒤로 4.6·미토스·페이블·5.5까지 거의 매달 새 모델", "화자 진술 · 검증하지 않음"),
        ("지난달 리만 가설이 풀렸다", "화자 진술 · 검증하지 않음"),
        ("돈 → 토큰 → 지능 → 노동", "화자의 비유 · 정의는 산업에서 통용되나 수치는 없음"),
        ("클로드 코드는 네온, 코덱스는 수파베이스를 더 고른다", "화자의 예시 · 실측 비교 아님"),
        ("모델이 다음 모델을 만드는 RSI가 돌기 시작하면 초지능까지 금방", "화자의 전망 · 검증 불가"),
    ],
    "s7_note": "자막은 자동 자막에 기반하며 고유명사 표기는 오탈자가 있을 수 있다. 챕터 시각은 설명란 기준이다.",
    "s8_t": "원문과 출처",
    "s8_p": "영상 원문, 자막 전문(한국어 자동 자막), 크레딧을 함께 둔다.",
    "details_sum": "자막 전문 펼치기",
    "link_h": "링크",
    "link_v": "YouTube 원문 (youtu.be/" + VIDEO_ID + ")",
    "ch_h": "채널",
    "ch_v": CHANNEL,
    "pub_h": "공개 · 길이",
    "pub_v": f"{PUBLISHED} · {DURATION}",
    "anatomy_th": ["항목", "값"],
    "footer_a": "원본 영상",
    "footer_b": "해부 · 정리",
    "footer_c": "수치는 영상 인용과 자동 분해 결과이며, 해석은 이 노트의 것이다.",
    "rights": "이 페이지는 원본 영상의 발화와 구성을 요약한 2차 노트다. 화면 이미지는 전부 SVG로 다시 그렸으며 영상 프레임이나 인물 사진을 쓰지 않았다. 권리자의 요청이 있으면 즉시 내린다.",
}

T["en"] = {
    "topbar": f"video teardown note / {DATE}",
    "kicker": "video teardown · year-end essay · direction of the AI era",
    "h1a": "1,000 hours with AI,",
    "h1b": "and the one thing left —",
    "h1em": "not speed, but what you want",
    "lede": "Not a subscribe-to-this-tool video: a year-end essay on where AI is taking the world as 2026 turns into 2027, and what that leaves for one person to do. The speaker is an indie developer (Jay Choi). Four chapters — speed, money and labour, what actually matters, the purpose of my life — converge on one question: once intelligence and labour can be bought with money, the only question left is what you do with it, and the answer comes from you, not from other people and not from an AI.",
    "meta_pub": "published",
    "meta_dur": "length",
    "meta_sub": "topics",
    "meta_subv": "speed · money and labour · purpose · will",
    "toc_title": "Contents",
    "toc": [
        ("s1", "At a glance"), ("s2", "Speed"), ("s3", "Money and labour"), ("s4", "What actually matters"),
        ("s5", "The purpose of my life"), ("s6", "On-screen craft"), ("s7", "How to read it"), ("s8", "Source"),
    ],
    "kpis": [
        ("8:41", "length"), ("5", "chapters in the description"), ("1% / 99%", "same time, different times"),
        ("8", "transcript paragraphs"), ("6,264", "views at capture"),
    ],
    "chapters": [
        ("0:00", "Intro"), ("0:41", "1. Speed"), ("2:15", "2. Money and labour"),
        ("3:23", "3. What actually matters"), ("5:46", "4. The purpose of my life"),
    ],
    "s1_t": "At a glance",
    "s1_p": "This is not a how-to-use-AI video. The speaker builds AI services solo, and his opening move is to dismiss the tool-tip genre: widening a technical gap by knowing the right tool is already out of season. He then walks through the pace of model releases, the way money now turns straight into labour, recursive self-improvement (RSI), and finally the purpose and identity of one person. The video ends with a request: before the new year, spend some time thinking about what you actually want.",
    "s1_small": "Figures quoted from the video are marked as the speaker's claim. Breakdown numbers come from an automatic analysis and are a hint only.",
    "chap_h": "Chapters (from the description)",
    "s2_t": "Speed — the same clock, different times",
    "s2_p1": "The speaker says the pace is absurd. Claude Opus 4.5 shipped exactly a year ago; since then Opus 4.6, Mythos, Fable and Opus 5.5 arrived almost monthly, each one moving what is possible up a notch. One year now feels like two or three used to, and he mentions that the Riemann hypothesis was solved last month (all of this is the speaker's word; this page has not verified it).",
    "s2_p2": "Then he asks: isn't that strange? There are companies making trillions of revenue with AI and lives being changed, yet around us little seems different. His explanation: capability grows exponentially while the speed at which ordinary people hear about it lags far behind, and the speed at which they actually use it lags even further. So we live in the same time and in different times at once — a tiny group inside the labs lives in the future, the 1% who use AI deeply live in today, and the other 99% live in the world of one or two years ago. The important part: that 99% is not people who avoid AI — people who have asked ChatGPT or Claude a question are in it.",
    "s2_cap_a": "The speaker's timeline as an SVG reconstruction — model names and dates are as he said them and are not independently verified.",
    "s2_cap_b": "The 1% / 99% diagram (SVG reconstruction) — one square of a 10×10 grid is the 1%. The 99% are not AI refusers but shallow users, which is the speaker's point.",
    "s2_note": "He also names why people resist change: delegating feels slower than doing it yourself, and you suspect you won't like the result anyway.",
    "s3_t": "Money and labour — put in money, get out labour",
    "s3_p1": "The speaker calls this the first period in which money turns directly into labour. Before, paying for work meant hiring people, training them and waiting until the work was in their hands; now money becomes tokens, tokens are intelligence, and that intelligence becomes labour immediately.",
    "s3_quote": "“Put in money, get tokens; tokens are intelligence; that intelligence becomes labour.”",
    "s3_p2": "Up to here it sounds like whoever has the most money wins, and the speaker says the opposite: seen small, work that used to take several people can now be done alone. Many companies are disappearing, but more companies are being created than are lost, and this is the best time yet for an individual to produce outsized results. So he asks viewers to look carefully at the flow of their own work.",
    "s3_cap": "Old chain vs new chain (SVG reconstruction). Top: hire people and wait until the skill settles. Bottom: money → tokens → intelligence → labour.",
    "s4_t": "What actually matters — the question changes",
    "s4_p1": "Is it already too late? He says no. That most people still live one or two years back means crossing over now still puts you ahead; barriers are falling and the opportunity is open to everyone. Since the Riemann hypothesis fell there is little disagreement about how far AI will go, that it passes humans in almost every field may be obvious, and AI research is no exception — models increasingly build the next model, which is called RSI, recursive self-improvement. It is a weak stage still, but if the loop starts turning, superintelligence may follow AGI quickly — that is his outlook.",
    "s4_p2": "So, paradoxically, thinking deeply about what future we want and what I actually want to do matters more than ever. If anyone can buy intelligence and labour with money, the only question left is what you do with it.",
    "s4_p3": "He also points at something most people miss: AI has taste too. Ask an AI to pick a database and Claude Code leans toward Neon while Codex leans toward Supabase. Talk to AI without your own taste and you end up on whatever side the AI picked; everyone using the same AI can drift in the same direction. Hence his conclusion: using AI a lot is not what makes the difference — knowing what you want is.",
    "s4_cap_a": "The RSI loop (SVG reconstruction). He calls it a weak stage and treats AGI and superintelligence as a forecast, not a fact.",
    "s4_cap_b": "AI taste example (SVG reconstruction) — the speaker's example: Claude Code leans to Neon, Codex to Supabase for a database choice. An impression, not a measured comparison.",
    "s5_t": "The purpose of my life — no one answers why for you",
    "s5_p1": "No one can predict the future, he says: a good part of his own talk may be wrong, and a year ago almost nobody predicted this pace. So start from smaller, personal questions — what am I making money for, what am I using AI for. Money and AI are means to choose the life I want, and the most important person is neither other people nor the AI: it is me.",
    "s5_quote": "“AI can answer how; nobody can answer why on your behalf.”",
    "s5_p2": "On finding what you want: every action has a purpose, and real change starts with changing the goal itself. Once you have decided “I am this kind of person”, a shaken identity shows up as anger or avoidance — and not moving to AI can be identity too (“I'm not a tech person”). But deciding the goal must never be handed to an AI: ask it and you get the AI's pick, not your answer. It is fine if no answer comes at once; holding the question longer teaches you more about yourself, and that is why philosophy and the humanities are back in fashion.",
    "s5_p3": "The biggest difference between AI and a person, he says, is will. An AI does anything it is told but does not want to do anything on its own. A person lives a finite life and so carries a small ember of will — which is what lets them have a purpose worth reaching. Once the purpose is clear, delegating and automating the details is easy: AI already knows every method.",
    "s5_p4": "He ends by asking viewers not to treat this speed only as a danger: if you are ready, it is not a risk but an opportunity arriving fast and in volume. And before the new year, spend time on the question “what do I want” — and share it in the comments if you like.",
    "s5_cap_a": "Why and how (SVG reconstruction) — the why and the will stay on the human side; the how sits on the AI side.",
    "s5_cap_b": "After the purpose is clear (SVG reconstruction) — purpose → delegating details → automation. “AI already knows the method,” he says.",
    "s6_t": "On-screen craft",
    "s6_p1": "The video is motion graphics: orange and white pixel-block characters and typography over a dark grid. Screens, tables and photos shown in the video are redrawn as SVG in this note.",
    "s6_cap": "A reconstruction of the video's motion-graphic motif (pixel blocks and an orange field) as SVG blocks. No video frames and no portrait photos are used.",
    "s6_p2": "The table below is the automatic shot breakdown. The classifier percentages are a hint only.",
    "s6_note": "The breakdown ran with OCR and packaging stages skipped; caption counts come from the platform's auto captions.",
    "s7_t": "How to read it",
    "s7_p": "The video mixes claims that need checking with its argument. The table lists what it says and what this page did about it. This page quotes the speaker; it has not independently verified the facts.",
    "s7_th": ["What the video says", "How this page treats it"],
    "s7_rows": [
        ("Opus 4.5 a year ago, then 4.6 · Mythos · Fable · 5.5 almost monthly", "speaker's statement · unverified"),
        ("the Riemann hypothesis was solved last month", "speaker's statement · unverified"),
        ("money → tokens → intelligence → labour", "his metaphor · the terms are industry usage, no figures given"),
        ("Claude Code leans to Neon, Codex to Supabase", "his example · not a measured comparison"),
        ("once RSI turns, superintelligence follows quickly", "his forecast · not verifiable"),
    ],
    "s7_note": "Captions come from the auto-caption track and may misspell names. Chapter times are the description's.",
    "s8_t": "Source",
    "s8_p": "The video, the full transcript (Korean auto captions) and credits.",
    "details_sum": "Show the full transcript",
    "link_h": "link",
    "link_v": "YouTube original (youtu.be/" + VIDEO_ID + ")",
    "ch_h": "channel",
    "ch_v": CHANNEL,
    "pub_h": "published · length",
    "pub_v": f"{PUBLISHED} · {DURATION}",
    "anatomy_th": ["item", "value"],
    "footer_a": "source video",
    "footer_b": "teardown by",
    "footer_c": "Numbers are the video's own and from the automatic breakdown; the reading is this note's.",
    "rights": "A secondary note summarising the video's speech and structure. All visuals are SVG redrawings; no frames or portrait photos are used. Removed on request from the rights holder.",
}

T["zh"] = {
    "topbar": f"视频解剖笔记 / {DATE}",
    "kicker": "视频解剖 · 年末随笔 · AI 时代的方向",
    "h1a": "用了一千小时 AI,",
    "h1b": "只悟到一件事——",
    "h1em": "不是速度，而是我到底想要什么",
    "lede": "这不是「订阅这个工具」的教程，而是一篇年末随笔：在 2027 年到来之前，AI 把世界带向哪里，其中一个人又该做什么。讲话者是一位独立开发者（Jay Choi）。四个章节——速度、钱与劳动、真正重要的东西、我人生的目的——最后都回到同一个问题上：当智能和劳动可以用钱直接买到，剩下的问题只有一个「买来做什么」，而答案来自你自己，不来自别人，也不来自 AI。",
    "meta_pub": "发布",
    "meta_dur": "时长",
    "meta_sub": "主题",
    "meta_subv": "速度 · 钱与劳动 · 目的 · 意志",
    "toc_title": "目录",
    "toc": [
        ("s1", "一览"), ("s2", "速度"), ("s3", "钱与劳动"), ("s4", "真正重要的东西"),
        ("s5", "我人生的目的"), ("s6", "画面与技艺"), ("s7", "阅读须知"), ("s8", "原文与出处"),
    ],
    "kpis": [
        ("8:41", "时长"), ("5", "简介章节"), ("1% / 99%", "同一时间，不同时代"),
        ("8", "字幕段落"), ("6,264", "播放量 · 抓取时"),
    ],
    "chapters": [
        ("0:00", "引言"), ("0:41", "1. 速度"), ("2:15", "2. 钱与劳动"),
        ("3:23", "3. 真正重要的东西"), ("5:46", "4. 我人生的目的"),
    ],
    "s1_t": "一览",
    "s1_p": "这不是「如何用好 AI」的视频。讲话者独自做 AI 产品，开篇就否定了工具清单路线：靠掌握某个技术工具拉开差距，时机已经不对。然后他依次讲了模型发布的速度、钱直接变成劳动的结构、递归自我改进（RSI），最后落到个人的目的与身份。结尾的请求很朴素：新年前，花点时间想想「我到底想要什么」。",
    "s1_small": "引用的数字标注为「讲话者主张」；自动分解的数字只是自动分析结果，仅供参考。",
    "chap_h": "章节（来自简介）",
    "s2_t": "速度 —— 同一时间，却在不同的时代",
    "s2_p1": "他说 AI 的发展速度快得离谱。Claude Opus 4.5 发布刚好一年，此后 Opus 4.6、Mythos、Fable、Opus 5.5 几乎每个月出新模型，每次都把能做之事推高一档。现在一年像过去的二三年，他并提到上月黎曼假说被解出（均为讲话者所说，本页未独立核实）。",
    "s2_p2": "接着他问：不奇怪吗？用 AI 做出万亿级营收的公司出现了，有人的人生被改变，可身边却似乎没什么变化。他的解释是：能力指数增长，而普通人「知道」的速度远远落后，「真正使用」的速度更慢。于是我们活在相同的时间，却活在不同的时代——实验室里的极少数活在未来，深度使用 AI 的 1% 活在今天，其余 99% 活在一两年前。关键点是：这 99% 并非不用 AI 的人，向 ChatGPT 或 Claude 提过问的人就属于其中。",
    "s2_cap_a": "根据讲话整理的模型时间线（SVG 重绘）——模型名与时间沿用视频说法，未独立核实。",
    "s2_cap_b": "「1% 与 99%」示意图（SVG 重绘）——右侧 10×10 格中一格代表 1%。讲话者强调：99% 不是拒绝 AI 的人，而是浅层使用者。",
    "s2_note": "他还提到人抗拒变化的原因：觉得自己做比交给 AI 更快，而且交出去后结果大概不合心意。",
    "s3_t": "钱与劳动 —— 投入钱，产出劳动",
    "s3_p1": "他说，现在事实上是第一次出现「钱直接变成劳动」的时期。过去要用钱买工作，得招人、培训、等他们熟练；现在钱变成 token，token 就是智能，智能直接变成劳动。",
    "s3_quote": "「投入钱变成 token，token 就是智能，而这份智能直接变成劳动。」",
    "s3_p2": "听到这里容易觉得「钱多的人通吃」，他的看法相反：往小处看，过去几个人才做的事现在一个人也能做。许多公司在消失，同时新成立的公司更多，这是个人能做出爆发式成绩的时期。所以他请观众认真回顾自己工作的流程。",
    "s3_cap": "旧链条与新链条对比（SVG 重绘）。上：招人并等到熟练；下：钱 → token → 智能 → 劳动。",
    "s4_t": "真正重要的东西 —— 问题变了",
    "s4_p1": "「已经晚了吗？」他的回答是相反。大部分人还活在一两年前，意味着现在跨过去仍然靠前；门槛越来越低，机会仍对所有人开放。黎曼假说被解出之后，对 AI 能走多远的反对几乎消失；AI 在几乎所有领域超过人类或许是显而易见的事，AI 研究也不例外——模型越来越多地制造下一个模型，这叫 RSI（递归自我改进）。他称这还是弱阶段，但一旦转起来，越过 AGI 直达超级智能也许很快——这是他的展望。",
    "s4_p2": "所以反过来说，现在更重要的是深入想清楚：我们希望什么样的未来、我真正想做什么。既然只要出钱谁都能买到智能与劳动，剩下的问题就只有「买来做什么」。",
    "s4_p3": "他还指出多数人忽略的一点：AI 也有偏好。让 AI 选数据库，Claude Code 更倾向 Neon，Codex 更倾向 Supabase。没有自己的品味去和 AI 讨论，最后会走向 AI 选的答案；大家都用同一个 AI，就可能一起朝同一个方向漂。因此他的结论是：用得多并不等于好，真正带来差别的是知道自己想要什么。",
    "s4_cap_a": "RSI 循环示意（SVG 重绘）。他说这还是弱阶段，AGI 与超级智能只是展望而非事实。",
    "s4_cap_b": "AI 偏好的例子（SVG 重绘）——讲话者的例子：选数据库时 Claude Code 偏 Neon、Codex 偏 Supabase。属印象式说法，不是实测比较。",
    "s5_t": "我人生的目的 —— 「为什么」没人能替你回答",
    "s5_p1": "他说未来本来就没人能预测，自己讲的内容大半也可能错，一年前几乎没人预料到今天的速度。所以要从不那么大而化之的个人问题开始：我为了什么赚钱、我为了什么目的使用 AI。钱和 AI 都是用来选择我想要的生活的手段，最重要的从来不是别人、也不是 AI，而是我自己。",
    "s5_quote": "「怎么做，AI 随时都能回答；为什么做，却没有人能替你回答。」",
    "s5_p2": "如何找到想要的东西：一切行为都有目的，真正的改变始于改变目标本身；而一旦认定「我就是这样的人」，身份被摇动时就会愤怒或回避——无法转向 AI，也可能是「我本来就不擅长技术」这类身份认同。但定目标这件事绝不能交给 AI：问 AI，出来的不是我的答案，而是 AI 选的答案。一次想不出来没关系，拿得越久越了解自己，他并说哲学与人文学科重新被重视也是同一道理。",
    "s5_p3": "他认为 AI 与人最大的差别是意志：AI 让它做什么都能做，却不会自己想做成什么；人活在有限的生命里，所以心里有一簇火苗般的意志，因此才能拥有非实现不可的目的与目标。目的清楚之后，把细节工作交给 AI、做自动化反而很简单——方法 AI 全都知道。",
    "s5_p4": "结尾他请大家不要把这种变化只当作危险：若已有准备，它不是风险，而是又快又多地到来的机会。也请在过年前花时间想想「我想要什么」，愿意的话在评论区分享。",
    "s5_cap_a": "WHY 与 HOW（SVG 重绘）——「为什么」与意志留在人这一侧，「怎么做」在 AI 这一侧。",
    "s5_cap_b": "目的清楚之后的流程（SVG 重绘）——目的 → 委托细节 → 自动化。他说「方法 AI 早已全都会」。",
    "s6_t": "画面与技艺",
    "s6_p1": "视频是动态图形风格：深色网格背景上铺橙色与白色的像素方块角色和排版。片中出现的界面、表格与照片在本笔记中全部以 SVG 重绘。",
    "s6_cap": "视频动态图形母题（像素方块与橙色场）的 SVG 方块重构。未使用视频帧或人物照片。",
    "s6_p2": "下表为自动分解结果。分类比例（代码渲染、3D 等）为自动分类，仅供参考。",
    "s6_note": "自动分解跳过了 OCR 与封装阶段；字幕数量以平台自动字幕为准。",
    "s7_t": "阅读须知",
    "s7_p": "视频里混有需要核实的说法。下表列出视频所说与本页的处理。本页只是转述讲话，并未独立核实事实。",
    "s7_th": ["视频的说法", "本页的处理"],
    "s7_rows": [
        ("一年前是 Opus 4.5，此后 4.6·Mythos·Fable·5.5 几乎每月一发", "讲话者陈述 · 未核实"),
        ("上个月黎曼假说被解出", "讲话者陈述 · 未核实"),
        ("钱 → token → 智能 → 劳动", "他的比喻 · 词是行业用语，未给数字"),
        ("Claude Code 偏 Neon，Codex 偏 Supabase", "他的例子 · 非实测比较"),
        ("RSI 一旦转起来，很快直达超级智能", "他的展望 · 无法核实"),
    ],
    "s7_note": "字幕来自自动字幕，专有名词可能有错字。章节时间来自简介。",
    "s8_t": "原文与出处",
    "s8_p": "视频原文、字幕全文（韩语自动字幕）与致谢。",
    "details_sum": "展开字幕全文",
    "link_h": "链接",
    "link_v": "YouTube 原文 (youtu.be/" + VIDEO_ID + ")",
    "ch_h": "频道",
    "ch_v": CHANNEL,
    "pub_h": "发布 · 时长",
    "pub_v": f"{PUBLISHED} · {DURATION}",
    "anatomy_th": ["项目", "值"],
    "footer_a": "原始视频",
    "footer_b": "解剖 · 整理",
    "footer_c": "数字来自视频引用与自动分解结果，解读属本笔记。",
    "rights": "本页为对原视频发言与结构的二次整理。画面全部以 SVG 重绘，未使用视频帧或人物照片。权利人若提出要求将立即撤下。",
}

T["ja"] = {
    "topbar": f"動画解剖ノート / {DATE}",
    "kicker": "動画解剖 · 年末エッセー · AI時代の方向",
    "h1a": "AI 1000時間を使って",
    "h1b": "気づいたただ一つのこと —",
    "h1em": "速さではなく、自分が何を望むか",
    "lede": "これは「このツールを登録せよ」という使い方案内ではない。2027年を目前に、AIが世界をどこへ運んでいくのか、その中で自分は何をすべきなのかを語る年末エッセーだ。話者はインディー開発者（Jay Choi）。速さ・お金と労働・本当に大事なこと・人生の目的という4章は、同じ問いに収束する。知能と労働がお金で買える時代になったとき残る問いは「それで何をするのか」一つであり、その答えは他人でもAIでもなく自分から出る、という。",
    "meta_pub": "公開",
    "meta_dur": "長さ",
    "meta_sub": "主題",
    "meta_subv": "速さ · お金と労働 · 目的 · 意志",
    "toc_title": "目次",
    "toc": [
        ("s1", "一目で"), ("s2", "速さ"), ("s3", "お金と労働"), ("s4", "本当に大事なこと"),
        ("s5", "人生の目的"), ("s6", "画面と演出"), ("s7", "読み方と限界"), ("s8", "原文と出典"),
    ],
    "kpis": [
        ("8:41", "長さ"), ("5", "説明欄のチャプター"), ("1% / 99%", "同じ時間、違う時代"),
        ("8", "字幕の段落"), ("6,264", "再生回数 · 取得時"),
    ],
    "chapters": [
        ("0:00", "イントロ"), ("0:41", "1. 速さ"), ("2:15", "2. お金と労働"),
        ("3:23", "3. 本当に大事なこと"), ("5:46", "4. 人生の目的"),
    ],
    "s1_t": "一目で",
    "s1_p": "AIの「上手な使い方」の動画ではない。話者はひとりでAIサービスを作るインディー開発者で、冒頭でツール紹介ものを退ける——技術的な差を開くにはもう時期が合わないという判断だ。そこからモデル公開の速さ、お金がそのまま労働に変わる構造、再帰的自己改善（RSI）、そして個人の目的とアイデンティティへと話を進める。最後に残るのは、新年の前に「自分は何を望むのか」を考える時間を取ってほしいという頼みだ。",
    "s1_small": "動画からの引用数値は「話者の主張」と記した。自動分解の数値は自動分析の結果で、参考程度だ。",
    "chap_h": "チャプター（説明欄より）",
    "s2_t": "速さ — 同じ時計で、違う時代に住む",
    "s2_p1": "話者は「発展速度が異常だ」と言う。Claude Opus 4.5が出たのはちょうど1年前、その後Opus 4.6からミトス、フェイブル、Opus 5.5までほぼ毎月新しいモデルが出て、そのたびにできることが一段上がったという。今の1年は以前の2〜3年のように過ぎ、先月にはリーマン予想が解かれたとも話す（いずれも話者の言葉で、本ページは独自に検証していない）。",
    "s2_p2": "そして「不思議ではないか」と問いかける。AIで兆単位の売上を作る会社が現れ、人生が変わる人もいるのに、周りはあまり変わっていないように見える。彼の説明はこうだ——能力は指数関数的に伸びるが、普通の人がそれを「知る」速度はずっと遅れ、実際に「使う」速度はさらに遅い。だから同じ時間を生きながら異なる時代に住んでいる。ラボの中の極小数はすでに未来に、AIを深く使う1%は今日に、残る99%は1〜2年前の世界に住む。大切なのは、この99%がAIを使わない人ではないという点だ——ChatGPTやClaudeに質問したことのある人がここに入る。",
    "s2_cap_a": "話者の主張を整理した年表（SVG再構成）— モデル名と時期は動画の表現のままで、独自の検証はしていない。",
    "s2_cap_b": "「1%と99%」の図式（SVG再構成）— 右の10×10マスのうち1マスが1%。99%はAIを避ける人ではなく浅く使った人、というのが話者の要点だ。",
    "s2_note": "人が変化を嫌う理由も挙げる——任せるより自分でやるほうが早い気がするし、どうせ任せても結果が気に入らない気がする、と。",
    "s3_t": "お金と労働 — お金を入れれば労働が出てくる",
    "s3_p1": "話者は「実質的に今は、初めてお金がそのまま労働に変わる時期だ」と言う。これまでは金で仕事をさせるには人を採り、教え、手に馴染むまで待つ必要があった。今はお金を入れればトークンになり、トークンは知能であり、その知能がそのまま労働に変わる。",
    "s3_quote": "「お金を入れるとトークンになり、トークンは知能であり、その知能がそのまま労働になる。」",
    "s3_p2": "ここまで聞くと金持ちの勝ちだと思うかもしれないが、話者は逆に見る——小さく見れば、以前は数人でやっていた仕事を今は一人でもできる。多くの会社が消える一方、それより多くの会社が新しく生まれ、個人が爆発的な成果を出せる時期だという。だから今やっている仕事の流れを一度真剣に見返してほしいと勧める。",
    "s3_cap": "旧い鎖と新しい鎖（SVG再構成）。上：人を採り馴染むまで待つ鎖。下：お金 → トークン → 知能 → 労働。",
    "s4_t": "本当に大事なこと — 問いが変わる",
    "s4_p1": "「もう遅いのか」という問いに、話者は逆だと答える。まだ大半が1〜2年前に住んでいるということは、今越えてもまだ前側にいるという意味で、参入障壁は下がり機会は誰にでも開かれている。リーマン予想が解かれて以降、AIがどこまで行くかに異論はほとんどなく、AIがほぼすべての分野で人間を越えるのは自明かもしれず、AI研究も例外ではない——モデルが次のモデルを作る仕事が増えており、それをRSI（再帰的自己改善）と呼ぶ。まだ弱い段階だが、この流れが回り始めればAGIを越え超知能まで急速かもしれない、というのが彼の見通しだ。",
    "s4_p2": "だから逆説的に、今どういう未来を望むのか、自分が本当にやりたいことは何かを深く見る作業がかつてなく重要になったと強調する。金さえ出せば誰でも知能と労働を買えるなら、残る問いは「それで何をするのか」だけだ。",
    "s4_p3": "もう一つ多くの人が見落とすのは「AIにも好みがある」ことだ。AIにデータベースを選ばせると、Claude CodeはNeonをより多く選び、CodexはSupabaseをより多く選ぶ傾向があるという。自分の好みなしにAIと話していると、結局AIが選んだ答えに流され、みなが同じAIを使うので同じ方向に進むこともある。だから「たくさん使うのが良いのではなく、差を生むのは自分が何を望むか知っていること」という結論になる。",
    "s4_cap_a": "RSIのループ図（SVG再構成）。話者は「まだ弱い段階」と言い、AGI・超知能は見通しにすぎない点を明確にしている。",
    "s4_cap_b": "AIの好みの例（SVG再構成）— 話者の例：データベース選択でClaude CodeはNeon、CodexはSupabase。実測比較ではなく印象の話だ。",
    "s5_t": "人生の目的 — 「なぜ」は誰も代わりに答えられない",
    "s5_p1": "未来は誰にも予測できない、と話者は言う。自分の話もかなり外れるかもしれず、1年前に今の速さを予測した人はほとんどいなかった。だから未来を考えるより、ずっと小さく個人的な問いから始めるべきだ——自分は何のために稼ぐのか、何の目的でAIを使うのか。金もAIも、自分が望む人生を選ぶための手段であり、いつも大事なのは他人でもAIでもなく自分自身だ。",
    "s5_quote": "「どうやるかはAIがいくらでも答えられるが、なぜやるかは誰も代わりに答えてくれない。」",
    "s5_p2": "望むものの見つけ方として「すべての行動には目的がある」「本当の変化は目標そのものを変えることから始まる」を挙げ、一度「自分はこういう人だ」と決めると、アイデンティティが揺らぐとき怒ったり避けたりするという。AIへ移れないのも「自分はもともと技術に向かない人だ」というアイデンティティのせいかもしれない。それでも目標を決めることだけは決してAIに任せてはいけないと強調する——AIに聞けば自分の答えではなくAIが選んだ答えが出るからだ。一度で答えが出なくてもよく、長く抱えるほど自分を知れるといい、哲学や人文が再び注目される理由も同じ文脈だと見る。",
    "s5_p3": "話者が挙げるAIと人間の最大の違いは意志だ。AIは命じられれば何でもやるが、自分から何かを成し遂げたいとは思わない。人はいつか終わる有限の生を生きるので、心の片隅に火種のような意志を抱えて生きる。だからこそ成し遂げねばならない目的と目標を持てる。目的がはっきりすれば、中の細かい仕事をAIに任せ自動化するのはむしろ簡単だ——方法はAIがすでに全部知っている。",
    "s5_p4": "最後に、この速い変化を危険とだけ受け取らないでほしいと述べる。備えができているなら、それは危険ではなく、非常に速く大量に来る機会だ。そして新年の前に「自分は何を望むのか」を考える時間を取り、よければコメントで共有してほしいと頼む。",
    "s5_cap_a": "WHYとHOW（SVG再構成）— なぜと意志は人の側に、どうやるかはAIの側に残る。",
    "s5_cap_b": "目的がはっきりした後の流れ（SVG再構成）— 目的 → 細部の委譲 → 自動化。「方法はすでにAIが全部知っている」と話す。",
    "s6_t": "画面と演出",
    "s6_p1": "動画は暗いグリッドの背景にオレンジと白のピクセルブロックのキャラクターとタイポグラフィを重ねるモーショングラフィックだ。画面内の写真・表・画面キャプチャはすべてSVGで描き起こして本ノートに載せた。",
    "s6_cap": "動画のモーショングラフィックのモチーフ（ピクセルブロックとオレンジの面）をSVGブロックで再構成したもの。動画フレームや人物写真は使っていない。",
    "s6_p2": "下の表は自動分解の結果だ。分類の割合（コードレンダー・3Dなど）は自動分類で、参考程度だ。",
    "s6_note": "自動分解はOCRとパッケージング段階を省いて実行した。字幕の数はプラットフォームの自動字幕に基づく。",
    "s7_t": "読み方と限界",
    "s7_p": "動画には検証が要る主張が混じっている。下の表は動画が言ったことと本ページの扱いを整理したものだ。本ページは話者を引用しただけで、事実関係を独自に検証していない。",
    "s7_th": ["動画の言葉", "本ページの扱い"],
    "s7_rows": [
        ("1年前がOpus 4.5、その後に4.6・ミトス・フェイブル・5.5がほぼ毎月", "話者の陈述 · 未検証"),
        ("先月リーマン予想が解かれた", "話者の陈述 · 未検証"),
        ("お金 → トークン → 知能 → 労働", "比喩 · 用語は業界の用法だが数値はない"),
        ("Claude CodeはNeon、CodexはSupabaseをより選ぶ", "話者の例 · 実測比較ではない"),
        ("RSIが回り始めれば超知能まで急速", "話者の見通し · 検証不可"),
    ],
    "s7_note": "字幕は自動字幕に基づき、固有名詞の誤記があり得る。チャプターの時刻は説明欄による。",
    "s8_t": "原文と出典",
    "s8_p": "動画原文、字幕全文（韓国語の自動字幕）、クレジットを置く。",
    "details_sum": "字幕全文を開く",
    "link_h": "リンク",
    "link_v": "YouTube 原文 (youtu.be/" + VIDEO_ID + ")",
    "ch_h": "チャンネル",
    "ch_v": CHANNEL,
    "pub_h": "公開 · 長さ",
    "pub_v": f"{PUBLISHED} · {DURATION}",
    "anatomy_th": ["項目", "値"],
    "footer_a": "元動画",
    "footer_b": "解剖・整理",
    "footer_c": "数値は動画の引用と自動分解の結果で、解釈は本ノートのものだ。",
    "rights": "本ページは元動画の発話と構成を要約した二次ノートです。画面画像はすべてSVGで描き直し、動画フレームや人物写真は使っていません。権利者の申し出があれば即時に取下げます。",
}


# ------------------------------------------------------------------- SVG ---

def _svg(w, h, title, body):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{e(title)}" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="system-ui, sans-serif">' + body + '</svg>')


def _box(x, y, w, h, label, sub=None, fill="var(--paper-2)", stroke="var(--rule)", ink="var(--ink)", size=13.5):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}"/>']
    if sub:
        out.append(f'<text x="{x + w/2:.0f}" y="{y + h/2 - 4:.0f}" font-size="{size}" font-weight="600" '
                   f'text-anchor="middle" fill="{ink}">{e(label)}</text>')
        out.append(f'<text x="{x + w/2:.0f}" y="{y + h/2 + 15:.0f}" font-size="11.5" '
                   f'text-anchor="middle" fill="{ink}" opacity="0.78">{e(sub)}</text>')
    else:
        out.append(f'<text x="{x + w/2:.0f}" y="{y + h/2 + 5:.0f}" font-size="{size}" '
                   f'text-anchor="middle" fill="{ink}">{e(label)}</text>')
    return "".join(out)


def _arrow(x1, y1, x2, y2, color="var(--ink-3)", dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{color}" stroke-width="1.6" fill="none"{d} '
            f'marker-end="url(#ah)"/>')


def _defs():
    return ('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
            'orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--ink-3)"/></marker></defs>')


def svg_cadence(lang):
    L = {
        "ko": ("새 모델은 거의 매달 — 화자의 말", ["Opus 4.5", "Opus 4.6", "미토스", "페이블", "Opus 5.5"],
               ["1년 전", "그 뒤로", "", "", "까지"], "거의 매달 새 모델, 그때마다 할 수 있는 일이 한 단계씩",
               "요즘 1년 ≈ 예전 2~3년", "지난달 리만 가설이 풀렸다 (화자 주장)", "영상 주장 — 모델 이름·시점은 독립 검증하지 않음"),
        "en": ("A new model nearly every month — the speaker", ["Opus 4.5", "Opus 4.6", "Mythos", "Fable", "Opus 5.5"],
               ["a year ago", "then", "", "", "up to"], "a new model almost monthly, each one moving the possible up a notch",
               "one year now ≈ two or three used to be", "the Riemann hypothesis fell last month (his claim)", "speaker's claim — names and dates not verified here"),
        "zh": ("几乎每月一个新模型——讲话者", ["Opus 4.5", "Opus 4.6", "Mythos", "Fable", "Opus 5.5"],
               ["一年前", "此后", "", "", "为止"], "几乎每月新模型，每次都把能做的事推高一档",
               "现在一年 ≈ 过去的二三年", "上月黎曼假说被解出（讲话者主张）", "讲话者主张——模型名与时间未独立核实"),
        "ja": ("新モデルはほぼ毎月 — 話者の言葉", ["Opus 4.5", "Opus 4.6", "ミトス", "フェイブル", "Opus 5.5"],
               ["1年前", "その後", "", "", "まで"], "ほぼ毎月新しいモデル、そのたびにできることが一段ずつ",
               "今の1年 ≈ 昔の2〜3年", "先月リーマン予想が解かれた（話者の主張）", "話者の主張 — モデル名・時期は独自検証していない"),
    }[lang]
    title, chips, subs, line1, line2, line3, foot = L
    W, H = 880, 250
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    bw, gap, x0 = 148, 30, 24
    for i, c in enumerate(chips):
        x = x0 + i * (bw + gap)
        fill = "var(--accent)" if i == len(chips) - 1 else "var(--paper-2)"
        ink = "var(--paper)" if i == len(chips) - 1 else "var(--ink)"
        p.append(_box(x, 52, bw, 54, c, subs[i] or None, fill=fill, ink=ink, size=13))
        if i < len(chips) - 1:
            p.append(_arrow(x + bw + 4, 79, x + bw + gap - 4, 79))
    p.append(f'<text x="24" y="146" font-size="13.5" fill="var(--ink-2)">{e(line1)}</text>')
    p.append(f'<rect x="24" y="162" width="420" height="34" rx="6" fill="var(--paper-2)" stroke="var(--rule)"/>')
    p.append(f'<text x="40" y="184" font-size="13" fill="var(--ink)">{e(line2)}</text>')
    p.append(f'<rect x="468" y="162" width="388" height="34" rx="6" fill="var(--paper-2)" stroke="var(--rule)"/>')
    p.append(f'<text x="484" y="184" font-size="12.5" fill="var(--accent-2)">{e(line3)}</text>')
    p.append(f'<text x="24" y="{H-16}" font-size="11.5" fill="var(--accent-2)">{e(foot)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_layers(lang):
    L = {
        "ko": ("같은 시간을 살면서, 서로 다른 시간에 산다", ["연구소 안의 극소수", "이미 미래를 산다"],
               ["AI를 깊게 쓰는 1%", "오늘을 산다"], ["나머지 99%", "1~2년 전 세상에 산다"],
               "단, 99%는 AI를 안 쓰는 사람이 아니다 — 챗GPT·클로드에 질문해 본 사람들", "10×10칸 중 한 칸 = 1%"),
        "en": ("Same clock, different times", ["a tiny group inside the labs", "already living in the future"],
               ["the 1% who use AI deeply", "living in today"], ["the other 99%", "living in the world of 1–2 years ago"],
               "the 99% are not AI refusers — they are people who have asked ChatGPT or Claude", "one square in a 10×10 grid = 1%"),
        "zh": ("同一时间，却在不同的时代", ["实验室里的极少数", "已活在未来"],
               ["深度使用 AI 的 1%", "活在今天"], ["其余 99%", "活在一两年前的世界"],
               "注意：99% 不是不用 AI 的人，而是向 ChatGPT、Claude 提过问的人", "10×10 格中的一格 = 1%"),
        "ja": ("同じ時計で、違う時代に住む", ["ラボの中のごく少数", "すでに未来に住む"],
               ["AIを深く使う1%", "今日に住む"], ["残る99%", "1〜2年前の世界に住む"],
               "ただし99%はAIを使わない人ではない — ChatGPTやClaudeに質問したことのある人たち", "10×10マスのうち1マス = 1%"),
    }[lang]
    title, r1, r2, r3, note, glabel = L
    W, H = 880, 300
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    rows = [(r1, "var(--accent-2)", "var(--paper)"), (r2, "var(--accent)", "var(--paper)"), (r3, "var(--paper-2)", "var(--ink)")]
    for i, ((lab, sub), fill, ink) in enumerate(rows):
        y = 48 + i * 68
        p.append(_box(24, y, 470, 56, lab, sub, fill=fill, ink=ink))
    # 10x10 grid, 1 accent square
    gx, gy, cell, gapc = 560, 48, 22, 4
    idx = 0
    for r in range(10):
        for c in range(10):
            x = gx + c * (cell + gapc)
            y = gy + r * (cell + gapc)
            fill = "var(--accent)" if idx == 0 else "var(--paper-2)"
            p.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{fill}" stroke="var(--rule)"/>')
            idx += 1
    p.append(f'<text x="{gx}" y="{gy + 10 * (cell + gapc) + 8}" font-size="11.5" fill="var(--ink-3)">{e(glabel)}</text>')
    p.append(f'<text x="24" y="{H-14}" font-size="12" fill="var(--accent-2)">{e(note)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_chain(lang):
    L = {
        "ko": ("돈이 곧바로 노동으로 — 옛 사슬과 새 사슬", "옛 사슬", ["사람을 뽑고", "가르치고", "손에 익을 때까지 기다린다", "노동"],
               "몇 달 ~ 몇 년", "새 사슬", ["돈", "토큰", "지능", "노동"], "즉시", "화자의 말: “실제로는 처음으로 돈이 곧바로 노동으로 바뀌는 시기”"),
        "en": ("Money straight into labour — old chain and new chain", "old chain", ["hire people", "train them", "wait until the skill settles", "labour"],
               "months to years", "new chain", ["money", "tokens", "intelligence", "labour"], "immediate", "the speaker: “the first period in which money turns directly into labour”"),
        "zh": ("钱直接变成劳动——旧链条与新链条", "旧链条", ["招人", "培训", "等到熟练", "劳动"],
               "数月～数年", "新链条", ["钱", "token", "智能", "劳动"], "即时", "讲话者：\"第一次出现钱直接变成劳动的时期\""),
        "ja": ("お金がそのまま労働に — 旧い鎖と新しい鎖", "旧い鎖", ["人を採り", "教え", "馴染むまで待つ", "労働"],
               "数か月〜数年", "新しい鎖", ["お金", "トークン", "知能", "労働"], "即時", "話者の言葉：「初めてお金がそのまま労働に変わる時期」"),
    }[lang]
    title, ta, a, taga, tb, b, tagb, foot = L
    W, H = 880, 290
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    def row(y, tag, items, tag_s, accent):
        out = [f'<text x="24" y="{y - 10}" font-size="12" fill="var(--ink-3)">{e(tag)} · {e(tag_s)}</text>']
        bw, gap, x0 = 176, 34, 24
        for i, it in enumerate(items):
            x = x0 + i * (bw + gap)
            fill = "var(--accent)" if (accent and i == len(items) - 1) else "var(--paper-2)"
            ink = "var(--paper)" if (accent and i == len(items) - 1) else "var(--ink)"
            out.append(_box(x, y, bw, 50, it, fill=fill, ink=ink, size=13))
            if i < len(items) - 1:
                out.append(_arrow(x + bw + 3, y + 25, x + bw + gap - 3, y + 25))
        return "".join(out)
    p.append(row(66, ta, a, taga, False))
    p.append(row(170, tb, b, tagb, True))
    p.append(f'<text x="24" y="{H-14}" font-size="12" fill="var(--accent-2)">{e(foot)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_rsi(lang):
    L = {
        "ko": ("RSI — 모델이 다음 모델을 만든다 (화자: 아직 약한 단계)", ["모델", "다음 모델", "다음 모델 …"],
               "AGI → 초지능? (화자의 전망, 검증 불가)", "이 루프가 제대로 돌기 시작하면 금방이라는 것이 화자의 전망"),
        "en": ("RSI — a model builds the next model (the speaker: still a weak stage)", ["model", "next model", "next model …"],
               "AGI → superintelligence? (his forecast, not verifiable)", "his outlook: once this loop turns properly, it may be quick"),
        "zh": ("RSI——模型制造下一个模型（讲话者：仍是弱阶段）", ["模型", "下一个模型", "下一个模型 …"],
               "AGI → 超级智能？（讲话者的展望，无法核实）", "他的展望：这个循环一旦真正转起来，也许很快"),
        "ja": ("RSI — モデルが次のモデルを作る（話者：まだ弱い段階）", ["モデル", "次のモデル", "次のモデル …"],
               "AGI → 超知能？（話者の見通し、検証不可）", "このループが本格的に回り始めれば速い、というのが話者の見通し"),
    }[lang]
    title, boxes, out_label, foot = L
    W, H = 880, 250
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    bw, gap, x0 = 220, 55, 24
    for i, b in enumerate(boxes):
        x = x0 + i * (bw + gap)
        fill = "var(--accent)" if i == 1 else "var(--paper-2)"
        ink = "var(--paper)" if i == 1 else "var(--ink)"
        p.append(_box(x, 60, bw, 56, b, fill=fill, ink=ink))
        if i < len(boxes) - 1:
            p.append(_arrow(x + bw + 4, 88, x + bw + gap - 4, 88))
    # return loop
    p.append('<path d="M646 120 C646 160, 120 160, 120 120" stroke="var(--ink-3)" stroke-width="1.6" fill="none" stroke-dasharray="5 4" marker-end="url(#ah)"/>')
    p.append(f'<rect x="24" y="176" width="832" height="34" rx="6" fill="var(--paper-2)" stroke="var(--rule)"/>')
    p.append(f'<text x="40" y="198" font-size="12.5" fill="var(--accent-2)">{e(out_label)}</text>')
    p.append(f'<text x="24" y="{H-14}" font-size="11.5" fill="var(--ink-3)">{e(foot)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_taste(lang):
    L = {
        "ko": ("AI에게도 취향이 있다 — 화자가 든 예", "Claude Code", "데이터베이스로 네온을 더 고른다",
               "Codex", "수파베이스를 더 선택한다",
               "내 취향 없이 AI와 이야기하면 결국 AI가 고른 답이 내 답이 된다", "실측 비교가 아닌 화자의 예시"),
        "en": ("AI has taste too — the speaker's example", "Claude Code", "leans toward Neon for a database",
               "Codex", "leans toward Supabase",
               "talk to AI without your own taste and its pick becomes your answer", "the speaker's example, not a measured comparison"),
        "zh": ("AI 也有偏好——讲话者的例子", "Claude Code", "选数据库时更倾向 Neon",
               "Codex", "更倾向 Supabase",
               "没有自己的口味去问 AI，AI 的选择就变成你的答案", "讲话者的例子，并非实测比较"),
        "ja": ("AIにも好みがある — 話者の例", "Claude Code", "データベースではNeonをより選ぶ",
               "Codex", "Supabaseをより選ぶ",
               "自分の好みなしにAIと話すと、AIが選んだ答えが自分の答えになる", "実測比較ではなく話者の例"),
    }[lang]
    title, n1, t1, n2, t2, foot, small = L
    W, H = 880, 250
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    for i, (n, t) in enumerate([(n1, t1), (n2, t2)]):
        x = 24 + i * 428
        p.append(f'<rect x="{x}" y="48" width="404" height="96" rx="8" fill="var(--paper-2)" stroke="var(--rule)"/>')
        p.append(f'<rect x="{x + 16}" y="64" width="6" height="64" rx="3" fill="var(--accent)"/>')
        p.append(f'<text x="{x + 36}" y="82" font-size="14" font-weight="700" fill="var(--ink)">{e(n)}</text>')
        p.append(f'<text x="{x + 36}" y="108" font-size="13" fill="var(--ink-2)">→</text>')
        p.append(f'<text x="{x + 60}" y="108" font-size="13" fill="var(--ink-2)">{e(t)}</text>')
    p.append(f'<text x="24" y="176" font-size="13" fill="var(--accent-2)">{e(foot)}</text>')
    p.append(f'<text x="24" y="{H-16}" font-size="11.5" fill="var(--ink-3)">{e(small)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_why(lang):
    L = {
        "ko": ("WHY와 HOW", "WHY", "왜 하는가", "사람", "답은 나에게서 나온다", "HOW", "어떻게 하는가", "AI", "AI가 얼마든지 답해 준다",
               "가장 큰 차이 = 의지: AI는 시키면 다 하지만 스스로 해내고 싶어 하지 않는다"),
        "en": ("WHY and HOW", "WHY", "why do it", "a person", "the answer comes from you", "HOW", "how to do it", "AI", "AI can answer this freely",
               "the biggest difference = will: AI does anything it is told, but does not want to do anything on its own"),
        "zh": ("WHY 与 HOW", "WHY", "为什么做", "人", "答案来自我自己", "HOW", "怎么做", "AI", "AI 随时都能回答",
               "最大的差别 = 意志：AI 让做什么都能做，却不会自己想做成什么"),
        "ja": ("WHY と HOW", "WHY", "なぜやるか", "人", "答えは自分から出る", "HOW", "どうやるか", "AI", "AIがいくらでも答える",
               "最大の違い = 意志：AIは命じられれば何でもやるが、自ら成し遂げたいとは思わない"),
    }[lang]
    title, w1, w2, w3, w4, h1, h2, h3, h4, foot = L
    W, H = 880, 280
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    for i, (tag, q, who, note) in enumerate([(w1, w2, w3, w4), (h1, h2, h3, h4)]):
        x = 24 + i * 428
        fill = "var(--accent)" if i == 0 else "var(--paper-2)"
        ink = "var(--paper)" if i == 0 else "var(--ink)"
        p.append(f'<rect x="{x}" y="48" width="404" height="150" rx="8" fill="{fill}" stroke="var(--rule)"/>')
        p.append(f'<text x="{x + 24}" y="84" font-size="12" letter-spacing="1.5" fill="{ink}" opacity="0.75">{e(tag)}</text>')
        p.append(f'<text x="{x + 24}" y="118" font-size="22" font-weight="700" fill="{ink}">{e(q)}</text>')
        p.append(f'<text x="{x + 24}" y="150" font-size="15" fill="{ink}" opacity="0.85">{e(who)}</text>')
        p.append(f'<text x="{x + 24}" y="178" font-size="12" fill="{ink}" opacity="0.75">{e(note)}</text>')
    p.append(f'<text x="24" y="{H-16}" font-size="12" fill="var(--accent-2)">{e(foot)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_steps(lang):
    L = {
        "ko": ("목적이 분명해지면", ["목적 (왜)", "세부 일 위임", "자동화"], "방법은 이미 AI가 전부 알고 있다", "화자의 말: 목적이 분명하면 그 안의 세세한 일을 AI에게 맡기고 자동화하는 건 생각보다 정말 간단하다"),
        "en": ("Once the purpose is clear", ["purpose (why)", "delegate the details", "automate"], "AI already knows every method", "the speaker: once the purpose is clear, delegating and automating the details is really quite simple"),
        "zh": ("目的清楚之后", ["目的（为什么）", "委托细节", "自动化"], "方法 AI 已经全都知道", "讲话者：目的清楚之后，把里面的细节交给 AI 自动化，其实相当简单"),
        "ja": ("目的がはっきりすれば", ["目的（なぜ）", "細部を委譲", "自動化"], "方法はすでにAIが全部知っている", "話者：目的がはっきりすれば、中の細かい仕事をAIに任せ自動化するのは案外簡単だ"),
    }[lang]
    title, steps, box, foot = L
    W, H = 880, 240
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    bw, gap = 220, 50
    for i, s in enumerate(steps):
        x = 24 + i * (bw + gap)
        fill = "var(--accent)" if i == 0 else "var(--paper-2)"
        ink = "var(--paper)" if i == 0 else "var(--ink)"
        p.append(_box(x, 58, bw, 56, s, fill=fill, ink=ink))
        if i < 2:
            p.append(_arrow(x + bw + 4, 86, x + bw + gap - 4, 86))
    p.append(f'<rect x="24" y="140" width="832" height="34" rx="6" fill="var(--paper-2)" stroke="var(--rule)"/>')
    p.append(f'<text x="40" y="162" font-size="12.5" fill="var(--ink-2)">{e(box)}</text>')
    p.append(f'<text x="24" y="{H-14}" font-size="11.5" fill="var(--accent-2)">{e(foot[:110])}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_blocks(lang):
    title = {"ko": "영상 모션그래픽 모티프 (SVG 재구성)", "en": "Video motion-graphic motif (SVG reconstruction)",
             "zh": "视频动态图形母题（SVG 重绘）", "ja": "動画モーショングラフィックのモチーフ（SVG再構成）"}[lang]
    W, H = 880, 220
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    p.append('<rect x="24" y="50" width="832" height="120" rx="8" fill="var(--paper-2)" stroke="var(--rule)"/>')
    # pixel blocks
    for i in range(9):
        x = 60 + i * 44
        big = i in (2, 6)
        h = 44 if big else 30
        y = 152 - h
        fill = "var(--accent)" if i % 3 == 1 else "var(--ink-3)"
        p.append(f'<rect x="{x}" y="{y}" width="30" height="{h}" rx="3" fill="{fill}"/>')
        p.append(f'<rect x="{x + 6}" y="{y + 8}" width="6" height="6" rx="1" fill="var(--paper-2)"/>')
        p.append(f'<rect x="{x + 18}" y="{y + 8}" width="6" height="6" rx="1" fill="var(--paper-2)"/>')
    p.append('<rect x="470" y="82" width="360" height="66" rx="8" fill="var(--accent)" opacity="0.9"/>')
    p.append('<text x="650" y="121" font-size="15" font-weight="700" text-anchor="middle" fill="var(--paper)">'
             + e({"ko": "어두운 격자 · 오렌지 · 흰 픽셀", "en": "dark grid · orange · white pixels",
                  "zh": "深色网格 · 橙色 · 白色像素", "ja": "暗いグリッド · オレンジ · 白いピクセル"}[lang]) + '</text>')
    p.append(f'<text x="24" y="{H-14}" font-size="11.5" fill="var(--ink-3)">'
             + e({"ko": "영상 프레임·인물 사진 없음 — 블록 도형으로만 재구성",
                  "en": "no video frames or portrait photos — blocks only",
                  "zh": "无视频帧、无人物照片——仅用方块重构",
                  "ja": "動画フレーム・人物写真なし — ブロックのみで再構成"}[lang]) + '</text>')
    return _svg(W, H, title, _defs() + "".join(p))


CHARTS = {
    "cadence": svg_cadence, "layers": svg_layers, "chain": svg_chain, "rsi": svg_rsi,
    "taste": svg_taste, "why": svg_why, "steps": svg_steps, "blocks": svg_blocks,
}


def page(lang, paras, anatomy):
    t = T[lang]
    pre = "" if lang == "ko" else "../"
    home = f"https://{OWNER}.github.io/{SLUG}/"
    sw = []
    for l in LANGS:
        if l == lang:
            href = ""
        elif lang == "ko":
            href = f"{l}/"
        else:
            href = f"../{l}/"
        sw.append(f'<a class="{"on" if l == lang else ""}" href="{href}">{LANG_LABEL[l]}</a>')
    sw_html = "".join(sw)
    toc = "".join(f'<a href="#{i}">{e(lab)}</a>' for i, lab in t["toc"])
    kpis = "".join(f'<div class="kpi"><span class="v">{e(v)}</span><span class="k">{e(k)}</span></div>' for v, k in t["kpis"])
    chapters = "".join(
        f'<div class="tl-row"><span class="tl-time">{e(a)}</span><div><div class="tl-title">{e(b)}</div></div></div>'
        for a, b in t["chapters"])
    s7_th = "".join(f'<th>{e(x)}</th>' for x in t["s7_th"])
    s7_rows = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td></tr>' for a, b in t["s7_rows"])
    anat_th = "".join(f'<th>{e(x)}</th>' for x in t["anatomy_th"])
    anat_rows = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td></tr>' for a, b in anatomy["rows"][lang])
    script = "".join(f'<p>{e(x)}</p>' for x in paras)
    charts = {k: fn(lang) for k, fn in CHARTS.items()}

    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['h1a'])} {e(t['h1em'])} · {e(VIDEO_TITLE)}</title>
<meta name="description" content="{e(t['lede'])}">
<meta name="theme-color" content="#ebf0ed" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111b22" media="(prefers-color-scheme: dark)">
<script>(function(){{try{{var r=document.documentElement;var s=localStorage.getItem('theme');if(s==='light'||s==='dark'){{r.dataset.theme=s;return;}}var o=!!(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches);r.dataset.theme=o?'dark':'light';}}catch(e){{}}}})();</script>
<link rel="stylesheet" href="{pre}styles.css">
<link rel="alternate" hreflang="ko" href="{home}">
<link rel="alternate" hreflang="en" href="{home}en/">
<link rel="alternate" hreflang="zh" href="{home}zh/">
<link rel="alternate" hreflang="ja" href="{home}ja/">
<link rel="alternate" hreflang="x-default" href="{home}">
</head>
<body>

<div class="topbar">
  <div class="wrap">
    <span>{e(t['topbar'])}</span>
    <span class="right">
      <button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>
      <span class="langs">{sw_html}</span>
    </span>
  </div>
</div>

<header class="wrap">
  <div class="hero">
    <div>
      <p class="kicker">{e(t['kicker'])}</p>
      <h1>{e(t['h1a'])}<br>{e(t['h1b'])}<br><em>{e(t['h1em'])}</em></h1>
      <p class="lede">{e(t['lede'])}</p>
    </div>
    <dl class="hero-meta">
      <dt>{e(t['meta_pub'])}</dt><dd>{PUBLISHED} · {e(t['meta_dur'])} {DURATION}</dd>
      <dt>{e(t['meta_sub'])}</dt><dd>{e(t['meta_subv'])}</dd>
      <dt>src</dt><dd>{e(CHANNEL)}<br>「{e(VIDEO_TITLE)}」</dd>
    </dl>
  </div>
</header>

<div class="wrap">
<div class="shell">

<aside class="toc">
  <div class="toc-title">{e(t['toc_title'])}</div>
  {toc}
</aside>

<main>

<section id="s1">
  <h2><span class="num">01</span>{e(t['s1_t'])}</h2>
  <p>{e(t['s1_p'])}</p>
  <div class="kpis">{kpis}</div>
  <h3>{e(t['chap_h'])}</h3>
  <div class="timeline">{chapters}</div>
  <p class="small">{e(t['s1_small'])}</p>
</section>

<section id="s2">
  <h2><span class="num">02</span>{e(t['s2_t'])}</h2>
  <p>{e(t['s2_p1'])}</p>
  <div class="chartwrap">{charts['cadence']}<p class="chartcap">{e(t['s2_cap_a'])}</p></div>
  <p>{e(t['s2_p2'])}</p>
  <div class="chartwrap">{charts['layers']}<p class="chartcap">{e(t['s2_cap_b'])}</p></div>
  <p class="note">{e(t['s2_note'])}</p>
</section>

<section id="s3">
  <h2><span class="num">03</span>{e(t['s3_t'])}</h2>
  <p>{e(t['s3_p1'])}</p>
  <blockquote class="big-quote">{e(t['s3_quote'])}</blockquote>
  <div class="chartwrap">{charts['chain']}<p class="chartcap">{e(t['s3_cap'])}</p></div>
  <p>{e(t['s3_p2'])}</p>
</section>

<section id="s4">
  <h2><span class="num">04</span>{e(t['s4_t'])}</h2>
  <p>{e(t['s4_p1'])}</p>
  <div class="chartwrap">{charts['rsi']}<p class="chartcap">{e(t['s4_cap_a'])}</p></div>
  <p>{e(t['s4_p2'])}</p>
  <p>{e(t['s4_p3'])}</p>
  <div class="chartwrap">{charts['taste']}<p class="chartcap">{e(t['s4_cap_b'])}</p></div>
</section>

<section id="s5">
  <h2><span class="num">05</span>{e(t['s5_t'])}</h2>
  <p>{e(t['s5_p1'])}</p>
  <blockquote class="big-quote">{e(t['s5_quote'])}</blockquote>
  <p>{e(t['s5_p2'])}</p>
  <div class="chartwrap">{charts['why']}<p class="chartcap">{e(t['s5_cap_a'])}</p></div>
  <p>{e(t['s5_p3'])}</p>
  <div class="chartwrap">{charts['steps']}<p class="chartcap">{e(t['s5_cap_b'])}</p></div>
  <p>{e(t['s5_p4'])}</p>
</section>

<section id="s6">
  <h2><span class="num">06</span>{e(t['s6_t'])}</h2>
  <p>{e(t['s6_p1'])}</p>
  <div class="chartwrap">{charts['blocks']}<p class="chartcap">{e(t['s6_cap'])}</p></div>
  <p>{e(t['s6_p2'])}</p>
  <div class="tablewrap"><table>
    <thead><tr>{anat_th}</tr></thead>
    <tbody>{anat_rows}</tbody>
  </table></div>
  <p class="small">{e(t['s6_note'])}</p>
</section>

<section id="s7">
  <h2><span class="num">07</span>{e(t['s7_t'])}</h2>
  <p>{e(t['s7_p'])}</p>
  <div class="tablewrap"><table>
    <thead><tr>{s7_th}</tr></thead>
    <tbody>{s7_rows}</tbody>
  </table></div>
  <p class="small">{e(t['s7_note'])}</p>
</section>

<section id="s8">
  <h2><span class="num">08</span>{e(t['s8_t'])}</h2>
  <p>{e(t['s8_p'])}</p>
  <div class="tablewrap"><table><tbody>
    <tr><td>{e(t['link_h'])}</td><td><a href="https://youtu.be/{VIDEO_ID}" target="_blank" rel="noopener">{e(t['link_v'])}</a></td></tr>
    <tr><td>{e(t['ch_h'])}</td><td>{e(t['ch_v'])}</td></tr>
    <tr><td>{e(t['pub_h'])}</td><td>{e(t['pub_v'])}</td></tr>
  </tbody></table></div>
  <details class="script">
    <summary>{e(t['details_sum'])}</summary>
    <div id="scriptBody">{script}</div>
  </details>
</section>

</main>
</div>
</div>

<footer>
  <div class="wrap">
    <div>{e(t['footer_a'])}: <a href="https://youtu.be/{VIDEO_ID}" target="_blank" rel="noopener">{e(CHANNEL)}</a><br>
      {e(t['footer_b'])}: {OWNER} · {DATE}</div>
    <div>{e(t['footer_c'])}<br>{e(t['rights'])}</div>
  </div>
</footer>

<script src="{pre}theme.js" defer></script>
<script src="{pre}transcript.js" defer></script>
</body>
</html>
"""


def main():
    tr = (ROOT / "transcript.js").read_text(encoding="utf-8")
    paras = json.loads(tr[tr.index("["): tr.rindex("]") + 1])
    anatomy = json.loads((ROOT / "scripts" / "anatomy.json").read_text(encoding="utf-8"))
    for lang in LANGS:
        out = ROOT / ("index.html" if lang == "ko" else f"{lang}/index.html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang, paras, anatomy), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
