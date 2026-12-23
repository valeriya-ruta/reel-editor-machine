# Chatbot lesson 3 «Ланцюжки» (raw 20261223_165757)

Cleanup cut: `cut.py` → LESSON3-CUT.mp4, 17:58 (raw 21:04). 1920x1080 30 fps.
Times below are in the CUT.

## What was cut
- Long pauses (gaps > 0.55 s closed to ~0.35 s; silent runs > 0.7 s inside words shrunk).
- Retakes, keeping the clean take: «у нас є наш текст… на цьому все» (1:43), «Валідувати.» stumble (4:00),
  repeated «натискаємо на Створити змінну» (5:26), aborted «Отже, якщо ти хочеш…» (7:50),
  aborted «Тобто, якщо ти хочеш зробити перевірку підписки для…» (8:36),
  abandoned «Після того, як ми тут завершили…» x2 (10:12), first «І все, ми знаходимось знову в інтерфейсі» (13:54),
  first «Одна частина – це клод» (15:38), first take of «друга частина – застосунок» with the Google Play aside (16:27),
  «то додатньо,» (17:21), aborted «Тому якщо у вас будуть ще якісь питання» (17:26), second «я сподіваюся, що ми побачимось знову» (17:55).
- Kept on purpose: «Дала відео, отримала рілс» said twice (16:25, reads as emphasis).
- 17:03 she says «14 днів безкоштовно» (whisper misheard it as 40); any on-screen text says 14.

## Screenshot moments (SendPulse chain editor) — what each needs
| # | Cut time | What she explains | Screenshot needed | Animation on it |
|---|---|---|---|---|
| 1 | 0:17–0:31 | «Ланцюжки» button next to the trigger | HAVE: shots/s01-triggers-chains.png (other bots blurred) | circle «Ланцюжки» tab |
| 2 | 0:31–0:40 | scroll to the new trigger → «Редагувати ланцюжок» | HAVE: same shot, «Редагувати ланцюжок» top right of canvas | highlight button |
| 3 | 0:40–1:37 | template chain: 4 blocks, 2 types; filter conditions; green/red pins | whole template canvas | highlight green message blocks, then filter, underline «Підписався на сторінку: так», pulse green+red pins |
| 4 | 1:38–2:06 | inside a message block: text, button, «Додати» menu | open message block + open «Додати» menu | tick items one by one, strike out «Товар CRM» |
| 5 | 2:06–2:19 | «Індикатор» = typing dots | (optional) none — animated typing bubble | |
| 6 | 2:19–2:46 | «Картка» gallery | a card/gallery in the editor or how it looks in IG | swipe arrows |
| 7 | 2:46–3:16 | quick reply (she never uses it) | quick-reply setting / how tiny it looks on phone | red cross |
| 8 | 3:17–3:57 | «Чекати відповідь підписника» | that block's settings panel | highlight |
| 9 | 3:57–4:56 | validation list: рядок, число, дата, час, email, телефон, посилання, регулярний вираз, зображення/відео/документ | open validation dropdown | highlight рядок/email/телефон, grey out skipped ones |
| 10 | 4:59–5:09 | reply when the format is wrong | error-reply field | underline |
| 11 | 5:09–5:57 | save to a variable, «Створити змінну», names phone/email/name | variable field + create-variable dialog | type-on of «phone / email / name» |
| 12 | 5:57–6:25 | «Очікувати відповідь» timeout | that setting | highlight + clock |
| 13 | 6:25–7:06 | two texts in one message with an indicator between | message block with 2 texts + indicator | arrows 1 → dots → 2 |
| 14 | 7:06–7:50 | filter: «Підписався на сторінку» + «так», «Застосувати»; green/red pins to different blocks | filter settings + canvas with both pins wired | underline condition, trace green and red lines |
| 15 | 7:50–8:23 | trigger «Ключове слово під рілсом»; first message must be a message with a button («Дякую за інтерес») | first message block | highlight |
| 16 | 8:23–9:17 | subscription-check flow: «Далі» button → filter → «Чудово, клікай на кнопку» → lead-magnet link button | canvas of that flow (+ message edited to the lead-magnet text) | step-by-step path highlight |
| 17 | 9:17–10:12 | no-check variant: hover the blue link, «Видалити», message floats free, replace button with a link button | 3 shots: hover/delete, floating message, new link button | |
| 18 | 10:13–11:25 | left panel blocks: повідомлення, ланцюжок, дія, фільтр, пауза, AI агент | left panel | tick each as she names it |
| 19 | 11:25–12:15 | add a pause: drag the «Продовжити» pin → menu → Пауза; or drag Пауза from the left panel | pin with two blue dots, the pop-up menu, the new pause block | drag-path arrow |
| 20 | 12:15–13:12 | pause settings: період часу / до часу; «при неактивності» vs «завжди» | pause settings panel | highlight «завжди» |
| 21 | 13:12–13:40 | next message after the pause | canvas with pause → message | |
| 22 | 13:40–14:01 | «Зберегти» arrow → «Зберегти та вийти» → chains list | save dropdown | circle |

## No screenshots needed (can build now)
- 0:00 course intro clip, then «Урок 3 · Ланцюжки» as an animated overlay ON her video (no slides; Ruta, Dec 23).
- 14:01–14:19 recap: 3 ticks (підключити Instagram, тригери, ланцюжки).
- 14:19–15:35 her story: «2 рази на день · 3 місяці», follower count up, «3 000 підписників» (real stats screenshots from the library would be better).
- 15:35–16:27 system part 1 = Claude: analyses content, ideas, edits reels; «дала відео → отримала рілс».
- 16:27–17:03 part 2 = RUTA app: one voice note → рілс, карусель, Threads, сторітели (current app screens only).
- 17:03–17:26 offer: 14 days free, post 5 times → +1 month.
- 17:26–17:58 links below, follow IG + Threads, DM for a consultation (handles lower third).

## Screenshot inventory (shots/)
- s01-triggers-chains.png → #1, #2 (other bots blurred)
- b2-2 «сосіска» trigger card + chain + «Редагувати ланцюжок» → #2, #15
- b2-3 full canvas with left panel, filter, pause, note → #3, #14 (wiring), #16, #18, #21
- b2-4 open message block («Чудово! Клікайте…», «Отримати гайд» link button, Додати, Швидка відповідь) → #4, #7, #17 (link button)
- b2-5 «Додати» menu (Текст, Картинка, Файл, Картка, Аудіо, Відео, Індикатор, Товар CRM) → #4, #5, #6
- b2-6 «Чекати відповідь підписника» settings (Рядок, wrong-input message, змінна, 1 год, Швидка відповідь) → #7, #8, #10, #11 (part), #12
- b3-7 filter settings («Підписався…», «Так», Застосувати) → #14
- b3-8 filter condition list open on «Підписався на сторінку» → #14
- b3-9 «Продовжити» pin pulled out + block menu (Повідомлення … Пауза … Повтор) → #19
- b3-10 selected link, «Видалити обраний зв'язок / Видалити» → #17
- b4-11 save dropdown (Зберегти і надіслати собі / Зберегти та вийти / Поділитися) → #22
- b4-12 «Валідувати як» list open (Рядок … Зображення, відео чи документ) → #9
STILL MISSING: #11 «Створити змінну» dialog; #13 message with 2 texts + indicator; #20 pause settings. Optional: #6 card/gallery, #17 floating unlinked message.

## Render (Dec 23)
1. `python3 cut.py RAW.mp4 /tmp/l3/LESSON3-CUT.mp4` (plate, 17:58)
2. `python3 anim.py PLATE OUT --at t1,t2` for stills; full: 3 parallel chunks `--range F0 F1` (32344 frames / 3, ~12 min each), concat demuxer + plate audio → body.mp4
3. intro: `ffmpeg -i intro.mov -vf fps=30,format=yuv420p -c:v libx264 -crf 19` + audio `loudnorm=I=-14:TP=-1.5` (raw intro -22.5 LUFS vs lesson ~-13.3), concat demuxer intro + body → LESSON-3.mp4 (18:13, 32790 frames, 610 MB)
