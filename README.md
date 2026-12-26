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

**Автор · Author:** [AHAPXICT](https://github.com/juv4uk)

**Виправлення атрибуції:** машина й програмний інструмент не є автором чи співавтором. Деталі та аудит історичних підписів: [AUTHORSHIP-CORRECTION.md](AUTHORSHIP-CORRECTION.md).

Documentation entry point: [`CURRENT.md`](CURRENT.md).

Статус: RED4ext host adapter живе в [`adapter/`](adapter/). Він зібраний
проти pinned RED4ext SDK, завантажує host-neutral WSM runtime DLL, створює
Lisp-сесію та виконує один read-only вертикальний зріз через RED4ext log.

**Мета:** REPL / скрипти SENS у Cyberpunk 2077 (історична назва мови — `my-lisp`; аналогія CET/Lua, шлях RED4ext).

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
- Семантика мови — лише **[SENS](https://github.com/juv4uk/sens)** (історична назва — `my-lisp`).
- Self-hosting Lisp→asm — **[wsm-my-lisp](https://github.com/juv4uk/wsm-my-lisp)** (не Rust eval).
- Компіляція офлайн — **[cml](https://github.com/juv4uk/cml)**.

## Задачі

Див. `tasks.lisp`.


## Права та ВОЛЬНОСТІ

Канонічний текст у [LICENSE](LICENSE) — п'ять речень ВОЛЬНОСТЕЙ. Він виражає свободу користування, вивчення, зміни й творення нового, пам'ятання про волю іншого, недопущення панування над наступниками та прагнення залишати більше можливостей і менше залежності.

Реєстр сторонніх компонентів, авторів, джерел та умов: [NOTICE-third-party.md](NOTICE-third-party.md). Для pinned `RED4ext.SDK` там наведено точний upstream, Copyright і MIT-умови.

**Авторська робота власника — під ВОЛЬНОСТЯМИ; чужа — під її власною ліцензією.** Upstream, форки, дзеркала, імпортовані дерева, бібліотеки, залежності, сторонні тексти, дані, моделі, медіа та інші запозичення зберігають свої LICENSE, COPYING, NOTICE, SPDX, copyright й атрибуцію. Сам факт розміщення в нашому репозиторії не змінює походження.

Переваги ВОЛЬНОСТЕЙ — коротка людяна форма, простота ознайомлення, свобода досліджувати й творити, взаємність волі, рівність автора й отримувача перед принципом, свобода наступників і орієнтир на меншу залежність. Усе сказано в самому LICENSE; не приписуйте йому положень, яких у ньому немає.

Повна політика для агентів і provenance-межі: [LICENSING-POLICY.md](https://github.com/juv4uk/pravda/blob/master/docs/LICENSING-POLICY.md).


## Ліцензія та походження

Чужі твори, їхні автори й умови: [NOTICE-third-party.md](NOTICE-third-party.md).

**Авторство.** Авторська робота в цьому репозиторії є виключно роботою AHAPXICT. Автор не дозволяє применшувати його внесок у розвиток наук і технологій або приписувати його роботу машині чи іншій людині.

**Authorship.** The authored work in this repository is solely the work of AHAPXICT. The author does not permit belittling this contribution to science and technology, or attributing the work to a machine or to another person.

Під ВОЛЬНОСТЯМИ — авторська робота власника ([LICENSE](LICENSE)). Чужі твори, upstream-код, форки, vendor, submodule, залежності, тексти, дані, моделі та медіа зберігають власні ліцензії, attribution і NOTICE. Кореневий LICENSE не перелицензовує автоматично все дерево.

Переваги ВОЛЬНОСТЕЙ: свобода користування/вивчення/зміни/творення; взаємність волі; симетрія автора й користувача; повага до наступників; більше можливостей і менше залежності; коротке людське формулювання. Усе сказано в самому LICENSE.

Не називай ВОЛЬНОСТІ MIT/GPL/Apache, copyleft, public domain, OSI-approved або стандартним SPDX ID. Не вигадуй патентний grant, warranties, liability, termination, sublicensing, source disclosure, share-alike чи галузеві заборони. Не переносити VEPL/HFL-драфти в чинні умови. Не змінюй LICENSE без прямого рішення власника.



Повні правила й алгоритм перевірки: [міжрепозиторна політика ВОЛЬНОСТЕЙ](https://github.com/juv4uk/pravda/blob/master/docs/LICENSING-POLICY.md).

Історичні машинні записи авторства та співавторства в Git зафіксовані в [реєстрі корекцій атрибуції](https://github.com/juv4uk/pravda/blob/master/docs/AUTHORSHIP-CORRECTIONS-2026-12-23.md); ці записи не визнаються людським авторством.
