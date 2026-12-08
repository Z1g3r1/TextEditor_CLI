text = "Зима в этом году началась неожиданно рано. Снег укрыл город плотным белым одеялом, и деревья замерли в ожидании тепла. Люди спешат домой, укутавшись в шарфы, а в окнах домов загораются уютные огни. Горячий чай согревает руки и мысли, пока книги на полках ждут своего часа. Вечера становятся длиннее и спокойнее, ведь важно находить радость в мелочах. Каждый день приносит свои маленькие открытия, и нужно беречь моменты тишины. Снежинки танцуют за стеклом в бесконечном вальсе, предвещая скорые праздники. Главное — сохранять тепло в душе, ведь мир вокруг нас меняется к лучшему, надо просто уметь это замечать. Впереди много новых и важных дел, и жизнь продолжается, несмотря на любые холода."

text_length = len(text)
text_words = len(text.split(" "))
text_lines_req = text_length // 100 + 1
print(text_length, text_words, text_lines_req)
slicer_a = 0
slicer_b = 100

def output():
    for i in range(text_lines_req):
        s = str(i) + ". " + text[slicer_a:slicer_b].strip()
        slicer_a += 100
        slicer_b += 100
        print(s)
def find_symb():
    pass
def find_all_symb(s: str, symb: str):
    result = []
    start = 0
    while True:
        index = s.find(symb, start)
        if index == -1:
            break
        result.append(index)
        start = index + 1
    return result
print(find_all_symb(text, "а"))