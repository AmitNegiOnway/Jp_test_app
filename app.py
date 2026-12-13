import random
import streamlit as st

st.set_page_config(page_title="Japanese Vocabulary Practice", page_icon="🇯🇵", layout="centered")

# Each entry: (Japanese, hiragana, English)
BOOKS = {
    "Book 1": [
        ("名前", "なまえ", "name"), ("国", "くに", "country"), ("私", "わたし", "I / me"),
        ("父", "ちち", "father"), ("母", "はは", "mother"), ("子ども", "こども", "child"),
        ("日本", "にほん", "Japan"), ("水", "みず", "water"), ("食べます", "たべます", "to eat"),
        ("飲みます", "のみます", "to drink"), ("魚", "さかな", "fish"), ("肉", "にく", "meat"),
        ("好き", "すき", "like / favourite"), ("家", "いえ", "house / home"), ("新しい", "あたらしい", "new"),
        ("広い", "ひろい", "wide / spacious"), ("古い", "ふるい", "old"), ("上", "うえ", "above / up"),
        ("下", "した", "below / down"), ("中", "なか", "inside"), ("月", "つき", "moon"),
        ("火", "ひ", "fire"), ("木", "き", "tree"), ("金", "かね", "money / gold"),
        ("土", "つち", "soil / earth"), ("日", "ひ", "day / sun"), ("曜日", "ようび", "day of the week"),
        ("朝", "あさ", "morning"), ("昼", "ひる", "noon / daytime"), ("夜", "よる", "night"),
        ("時", "じ", "o'clock / hour"), ("分", "ふん", "minute"), ("半", "はん", "half"),
        ("枚", "まい", "counter for flat objects"), ("読みます", "よみます", "to read"),
        ("聞きます", "ききます", "to listen / ask"), ("見ます", "みます", "to see / watch"),
        ("本", "ほん", "book"), ("友だち", "ともだち", "friend"), ("何", "なに", "what"),
        ("年", "とし", "year"), ("今日", "きょう", "today"), ("今週", "こんしゅう", "this week"),
        ("今度", "こんど", "this time / next time"), ("東", "ひがし", "east"), ("南", "みなみ", "south"),
        ("会社", "かいしゃ", "company"), ("来ます", "きます", "to come"), ("西", "にし", "west"),
        ("北", "きた", "north"), ("行きます", "いきます", "to go"), ("乗ります", "のります", "to ride / get on"),
        ("大きい", "おおきい", "big"), ("小さい", "ちいさい", "small"), ("高い", "たかい", "high / expensive"),
        ("低い", "ひくい", "low"), ("前", "まえ", "front / before"), ("後ろ", "うしろ", "behind"),
        ("横", "よこ", "beside / side"), ("入口", "いりぐち", "entrance"), ("出口", "でぐち", "exit"),
        ("階", "かい", "floor / storey"), ("押す", "おす", "to push"), ("引く", "ひく", "to pull"),
        ("安い", "やすい", "cheap / inexpensive"), ("一", "いち", "one"), ("二", "に", "two"),
        ("三", "さん", "three"), ("四", "よん", "four"), ("五", "ご", "five"),
        ("六", "ろく", "six"), ("七", "なな", "seven"), ("八", "はち", "eight"),
        ("九", "きゅう", "nine"), ("十", "じゅう", "ten"), ("百", "ひゃく", "hundred"),
        ("万", "まん", "ten thousand"), ("休み", "やすみ", "holiday / rest"), ("映画", "えいが", "movie"),
        ("日本語", "にほんご", "Japanese language"), ("千", "せん", "one thousand"), ("円", "えん", "yen"),
        ("勉強します", "べんきょうします", "to study"), ("買います", "かいます", "to buy"),
        ("温泉", "おんせん", "hot spring"), ("予定", "よてい", "plan / schedule"),
        ("来週", "らいしゅう", "next week"), ("入ります", "はいります", "to enter"),
        ("会います", "あいます", "to meet"), ("旅行します", "りょこうします", "to travel"),
    ],
    "Book 2": [
        ("学生", "がくせい", "student"), ("仕事", "しごと", "work / job"), ("学校", "がっこう", "school"),
        ("元気", "げんき", "healthy / energetic"), ("生活", "せいかつ", "daily life"), ("忙しい", "いそがしい", "busy"),
        ("去年", "きょねん", "last year"), ("働く", "はたらく", "to work"), ("先週", "せんしゅう", "last week"),
        ("作る", "つくる", "to make"), ("人", "ひと", "person"), ("英語", "えいご", "English language"),
        ("音楽", "おんがく", "music"), ("習う", "ならう", "to learn"), ("犬", "いぬ", "dog"),
        ("話す", "はなす", "to speak"), ("家族", "かぞく", "family"), ("出かける", "でかける", "to go out"),
        ("夕方", "ゆうがた", "evening"), ("季節", "きせつ", "season"), ("花", "はな", "flower"),
        ("春", "はる", "spring"), ("同じ", "おなじ", "same"), ("夏", "なつ", "summer"),
        ("暑い", "あつい", "hot (weather)"), ("秋", "あき", "autumn"), ("冬", "ふゆ", "winter"),
        ("寒い", "さむい", "cold (weather)"), ("天気", "てんき", "weather"), ("今", "いま", "now"),
        ("晴れ", "はれ", "clear / sunny weather"), ("昨日", "きのう", "yesterday"), ("雨", "あめ", "rain"),
        ("明日", "あした", "tomorrow"), ("雪", "ゆき", "snow"), ("毎日", "まいにち", "every day"),
        ("風", "かぜ", "wind"), ("強い", "つよい", "strong"), ("町", "まち", "town"),
        ("静か", "しずか", "quiet"), ("店", "みせ", "shop / store"), ("有名", "ゆうめい", "famous"),
        ("食堂", "しょくどう", "cafeteria / dining hall"), ("多い", "おおい", "many / much"),
        ("便利", "べんり", "convenient"), ("少ない", "すくない", "few / little"), ("不便", "ふべん", "inconvenient"),
        ("遠い", "とおい", "far"), ("道", "みち", "road / way"), ("右", "みぎ", "right"),
        ("公園", "こうえん", "park"), ("左", "ひだり", "left"), ("銀行", "ぎんこう", "bank"),
        ("近く", "ちかく", "nearby"), ("お寺", "おてら", "Buddhist temple"), ("車", "くるま", "car"),
        ("神社", "じんじゃ", "Shinto shrine"), ("送る", "おくる", "to send / see someone off"),
        ("時間", "じかん", "time"), ("電車", "でんしゃ", "train"), ("場所", "ばしょ", "place"),
        ("待つ", "まつ", "to wait"), ("駅", "えき", "station"), ("止まる", "とまる", "to stop"),
        ("受付", "うけつけ", "reception / information desk"), ("着く", "つく", "to arrive"),
        ("門", "もん", "gate"), ("急ぐ", "いそぐ", "to hurry"), ("お金", "おかね", "money"),
        ("食事", "しょくじ", "meal"), ("博物館", "はくぶつかん", "museum"), ("動物園", "どうぶつえん", "zoo"),
        ("試合", "しあい", "match / game"), ("楽しい", "たのしい", "fun / enjoyable"),
        ("難しい", "むずかしい", "difficult"), ("登る", "のぼる", "to climb"), ("高校", "こうこう", "high school"),
        ("言う", "いう", "to say"), ("大学", "だいがく", "university"), ("書く", "かく", "to write"),
        ("練習", "れんしゅう", "practice"), ("漢字", "かんじ", "kanji"), ("無料", "むりょう", "free of charge"),
        ("貸す", "かす", "to lend"), ("教える", "おしえる", "to teach / tell"), ("説明する", "せつめいする", "to explain"),
        ("午前", "ごぜん", "a.m. / morning"), ("午後", "ごご", "p.m. / afternoon"), ("全部", "ぜんぶ", "all / everything"),
        ("回", "かい", "counter for times / occurrences"), ("教科書", "きょうかしょ", "textbook"),
        ("参加する", "さんかする", "to participate"), ("教室", "きょうしつ", "classroom"),
        ("先生", "せんせい", "teacher"), ("用意する", "よういする", "to prepare"),
        ("お茶", "おちゃ", "tea"), ("豚肉", "ぶたにく", "pork"), ("お酒", "おさけ", "alcohol / sake"),
        ("皿", "さら", "plate"), ("材料", "ざいりょう", "ingredients / materials"), ("売る", "うる", "to sell"),
        ("野菜", "やさい", "vegetables"), ("持って行く", "もっていく", "to take / bring along"),
        ("飲み物", "のみもの", "drink / beverage"), ("牛肉", "ぎゅうにく", "beef"), ("卵", "たまご", "egg"),
        ("料理", "りょうり", "cooking / dish"), ("お湯", "おゆ", "hot water"), ("味", "あじ", "taste / flavour"),
        ("甘い", "あまい", "sweet"), ("辛い", "からい", "spicy"), ("調理方法", "ちょうりほうほう", "cooking method"),
        ("苦手", "にがて", "not good at / dislike"), ("少し", "すこし", "a little"), ("数字", "すうじ", "number / numeral"),
        ("動く", "うごく", "to move"), ("電気", "でんき", "electricity / light"), ("使う", "つかう", "to use"),
        ("音", "おと", "sound"), ("終わる", "おわる", "to finish / end"), ("机", "つくえ", "desk"),
        ("お願いします", "おねがいします", "please"), ("都合", "つごう", "convenience / circumstances"),
        ("コピー機", "コピーき", "copy machine"), ("悪い", "わるい", "bad"), ("用事", "ようじ", "something to do / errand"),
        ("氏名", "しめい", "full name"), ("理由", "りゆう", "reason"), ("早く", "はやく", "early / quickly"),
        ("吸う", "すう", "to smoke / inhale"), ("取る", "とる", "to take"), ("連絡先", "れんらくさき", "contact information"),
        ("帰る", "かえる", "to return home"), ("別に", "べつに", "not particularly"), ("伝える", "つたえる", "to convey / tell"),
        ("熱", "ねつ", "fever / heat"), ("才", "さい", "years old"), ("薬", "くすり", "medicine"),
        ("痛い", "いたい", "painful / hurts"), ("病気", "びょうき", "illness"), ("病院", "びょういん", "hospital"),
        ("眠い", "ねむい", "sleepy"), ("寝る", "ねる", "to sleep / go to bed"), ("医者", "いしゃ", "doctor"),
        ("記入する", "きにゅうする", "to fill in / complete a form"), ("住所", "じゅうしょ", "address"),
        ("体", "からだ", "body"), ("足", "あし", "foot / leg"), ("顔", "かお", "face"),
        ("手", "て", "hand"), ("目", "め", "eye"), ("起きる", "おきる", "to wake up / get up"),
        ("耳", "みみ", "ear"), ("歩く", "あるく", "to walk"), ("口", "くち", "mouth"),
        ("走る", "はしる", "to run"), ("頭", "あたま", "head"), ("運動する", "うんどうする", "to exercise"),
        ("お父さん", "おとうさん", "father"), ("弟", "おとうと", "younger brother"),
        ("お母さん", "おかあさん", "mother"), ("妹", "いもうと", "younger sister"),
        ("兄", "あに", "older brother"), ("夫", "おっと", "husband"), ("お兄さん", "おにいさん", "older brother"),
        ("姉", "あね", "older sister"), ("お姉さん", "おねえさん", "older sister"),
        ("妻", "つま", "wife"), ("両親", "りょうしん", "parents"), ("女の子", "おんなのこ", "girl"),
        ("生まれる", "うまれる", "to be born"), ("お祝い", "おいわい", "celebration / gift"),
        ("思う", "おもう", "to think"), ("誕生日", "たんじょうび", "birthday"), ("選ぶ", "えらぶ", "to choose"),
        ("結婚", "けっこん", "marriage"), ("時計", "とけい", "clock / watch"), ("合格する", "ごうかくする", "to pass (an exam)"),
        ("男の子", "おとこのこ", "boy"), ("幸せ", "しあわせ", "happiness / happy"),
    ],
}

# Session state keeps the current shuffled deck and revealed answers independent.
if "book" not in st.session_state:
    st.session_state.book = "Book 1"
if "deck" not in st.session_state:
    st.session_state.deck = list(range(len(BOOKS[st.session_state.book])))
if "position" not in st.session_state:
    st.session_state.position = 0
if "revealed" not in st.session_state:
    st.session_state.revealed = {"english": False, "hiragana": False}
if "shuffle_mode" not in st.session_state:
    st.session_state.shuffle_mode = False

def start_book(book_name, shuffle=False):
    st.session_state.book = book_name
    st.session_state.deck = list(range(len(BOOKS[book_name])))
    if shuffle:
        random.shuffle(st.session_state.deck)
    st.session_state.position = 0
    st.session_state.revealed = {"english": False, "hiragana": False}
    st.session_state.shuffle_mode = shuffle

def next_card():
    cards = BOOKS[st.session_state.book]
    if st.session_state.position + 1 >= len(st.session_state.deck):
        st.session_state.deck = list(range(len(cards)))
        if st.session_state.shuffle_mode:
            random.shuffle(st.session_state.deck)
        st.session_state.position = 0
        st.toast("Deck completed! Starting a new round.")
    else:
        st.session_state.position += 1
    st.session_state.revealed = {"english": False, "hiragana": False}

def shuffle_deck():
    st.session_state.deck = list(range(len(BOOKS[st.session_state.book])))
    random.shuffle(st.session_state.deck)
    st.session_state.position = 0
    st.session_state.shuffle_mode = True
    st.session_state.revealed = {"english": False, "hiragana": False}

st.title("🇯🇵 Japanese Vocabulary Practice")
st.caption("Choose a book, recall the word, reveal an answer only when you want, and keep moving.")

selected_book = st.selectbox(
    "Choose your book",
    list(BOOKS.keys()),
    index=list(BOOKS.keys()).index(st.session_state.book),
)
if selected_book != st.session_state.book:
    start_book(selected_book)
    st.rerun()

cards = BOOKS[st.session_state.book]
total = len(st.session_state.deck)
position = st.session_state.position
current = cards[st.session_state.deck[position]]
kanji, hiragana, english = current

st.progress((position + 1) / total)
left, right = st.columns(2)
left.metric("Card", f"{position + 1} / {total}")
right.metric("Words in book", len(cards))

st.markdown("---")
st.markdown("<div style='text-align:center; color: #888; font-size: 0.9rem;'>WHAT DOES THIS MEAN?</div>", unsafe_allow_html=True)
st.markdown(
    f"""<div style='text-align:center; padding: 42px 12px; border-radius: 18px;
    background: rgba(128,128,128,0.10); margin: 14px 0 22px 0;'>
    <div style='font-size: clamp(3rem, 10vw, 5rem); font-weight: 600; line-height: 1.3;'>{kanji}</div>
    </div>""",
    unsafe_allow_html=True,
)

a, b = st.columns(2)
with a:
    if st.button("👁 Show English", use_container_width=True, key="show_english"):
        st.session_state.revealed["english"] = True
with b:
    if st.button("あ Show Hiragana", use_container_width=True, key="show_hiragana"):
        st.session_state.revealed["hiragana"] = True

answer_left, answer_right = st.columns(2)
with answer_left:
    if st.session_state.revealed["english"]:
        st.success(f"**English**\n\n{english}")
    else:
        st.info("English answer hidden")
with answer_right:
    if st.session_state.revealed["hiragana"]:
        st.success(f"**Hiragana**\n\n{hiragana}")
    else:
        st.info("Hiragana answer hidden")

st.markdown("")
n1, n2, n3 = st.columns([1, 1.3, 1])
with n1:
    if st.button("🔀 Shuffle", use_container_width=True):
        shuffle_deck()
        st.rerun()
with n2:
    if st.button("Next →", type="primary", use_container_width=True):
        next_card()
        st.rerun()
with n3:
    if st.button("↻ Restart", use_container_width=True):
        start_book(st.session_state.book, shuffle=st.session_state.shuffle_mode)
        st.rerun()

st.caption("Next works even when both answers are hidden. Answers reset automatically on every new card.")
