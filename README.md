<!-- vyshnia-logo -->
<h5 align="center"><samp>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;,-.&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;,'&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;/&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;.--'.-'&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;.&nbsp;&nbsp;\&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;'&nbsp;.&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;\&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`---'&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;.-~~~~~~~~~~~~~~~~~~~~~-.<br>
&nbsp;(&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;)<br>
&nbsp;`-.__.-~~-.__.-~~-.__.--'<br>
&nbsp;|&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;|<br>
&nbsp;|=======================|<br>
&nbsp;|&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;|<br>
&nbsp;|_______________________|
</samp></h5>

# my-lisp-cyberpunk

Documentation entry point: [`CURRENT.md`](CURRENT.md).

Статус: RED4ext host adapter живе в [`adapter/`](adapter/). Він зібраний
проти pinned RED4ext SDK, завантажує host-neutral WSM runtime DLL, створює
Lisp-сесію та виконує один read-only вертикальний зріз через RED4ext log.

**Мета:** REPL / скрипти my-lisp у Cyberpunk 2077 (аналогія CET/Lua, шлях RED4ext).

## Host runtime (міграція 2026-09-11, Phase C+D завершені)

**Канонічне й єдине місце** Windows embed runtime: [`host-runtime/`](host-runtime/) —
реальні закомічені джерела (`eval.rs`/`reader.rs`/`printer.rs`/`word.rs`/`ffi.rs`/
`asm/nucleus-win64.s`/`build.rs`), не sync-скрипт.

Раніше: `wsm-my-lisp/dll/` — видалено з їхнього боку (Phase D, коміт `1e1549a`).
Self-hosting SysV nucleus **не** переїжджав — він і далі в `wsm-my-lisp`.

```bash
cd host-runtime && git submodule update --init external/sens
cargo test --target x86_64-pc-windows-msvc
```

Див. [`host-runtime/MIGRATION.md`](host-runtime/MIGRATION.md) /
[`host-runtime/VENDOR.md`](host-runtime/VENDOR.md).

## Дисципліна

- v0 = **fixed host-dispatch**, без closures/callback-реєстрації.
- Цей репозиторій володіє Cyberpunk-specific RED4ext кодом **і** host-runtime DLL.
- Семантика мови — лише **[my-lisp](https://github.com/juv4uk/sens)**.
- Self-hosting Lisp→asm — **[wsm-my-lisp](https://github.com/juv4uk/wsm-my-lisp)** (не Rust eval).
- Компіляція офлайн — **[cml](https://github.com/juv4uk/cml)**.

## Задачі

Див. `tasks.lisp`.


## Права та ВОЛЬНОСТІ

Канонічний текст у [LICENSE](LICENSE) — п'ять речень ВОЛЬНОСТІ. Він виражає свободу користування, вивчення, зміни й творення нового, пам'ятання про волю іншого, недопущення панування над наступниками та прагнення залишати більше можливостей і менше залежності.

**Наша оригінальна робота — під ВОЛЬНОСТЯМИ; чужа — під її власною ліцензією.** Upstream, форки, дзеркала, імпортовані дерева, бібліотеки, залежності, сторонні тексти, дані, моделі, медіа та інші запозичення зберігають свої LICENSE, COPYING, NOTICE, SPDX, copyright й атрибуцію. Сам факт розміщення в нашому репозиторії не змінює походження.

Переваги ВОЛЬНОСТІ — коротка людяна форма, простота ознайомлення, свобода досліджувати й творити, взаємність волі, рівність автора й отримувача перед принципом, свобода наступників і орієнтир на меншу залежність. Це переваги етичного задуму, а не додаткові юридичні умови. Не приписуйте п'яти реченням окремих положень про комерційність, розповсюдження, субліцензування, патенти, copyleft, гарантії, відповідальність, припинення чи сумісність з іншими ліцензіями.

Повна політика для агентів, provenance-межі, переваги й чесно зазначені юридичні обмеження: [VOLNOSTI-POLICY.md](https://github.com/juv4uk/ecosystem/blob/master/docs/policy/VOLNOSTI-AND-AUTHORSHIP.md).


## Ліцензія та походження

Під ВОЛЬНОСТЯМИ — лише підтверджений оригінальний авторський внесок, на який автор має права ([LICENSE](LICENSE)). Чужі твори, upstream-код, форки, vendor, submodule, залежності, тексти, дані, моделі та медіа зберігають власні ліцензії, attribution і NOTICE. Кореневий LICENSE не перелицензовує автоматично все дерево.

Переваги ВОЛЬНОСТІ: свобода користування/вивчення/зміни/творення; взаємність волі; симетрія автора й користувача; повага до наступників; більше можливостей і менше залежності; коротке людське формулювання. Це етичні цінності, не нові юридичні гарантії.

Не називай ВОЛЬНОСТІ MIT/GPL/Apache, copyleft, public domain, OSI-approved або стандартним SPDX ID. Не вигадуй патентний grant, warranties, liability, termination, sublicensing, source disclosure, share-alike чи галузеві заборони. Не переносити VEPL/HFL-драфти в чинні умови. Не змінюй LICENSE/VOLNOSTI.md без прямого рішення власника.



Повні правила й алгоритм перевірки: [міжрепозиторна політика ВОЛЬНОСТІ](https://github.com/juv4uk/ecosystem/blob/master/docs/policy/VOLNOSTI-AND-AUTHORSHIP.md).
