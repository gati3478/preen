# Changelog

Each release is a tag, and the install lines on the pages at that tag fetch
from it. A major release moves where or how a file lands, or drops a flag; a
minor one adds a piece, a row, a flag or a check; a patch changes values,
fixes and docs.

## v3.7.0

The statusline needs cship 2.1.0 or newer, and `prompt/install.sh` refuses an
older one: a cship before that prints the new token count as `{used}k`.
Upgrade cship by either route on the statusline page, then run the install
line.

`prompt/cship.toml` renders from the session alone. `stdin_only` replaces the
once-a-day `ttl`, so the usage windows read no keychain and call no API. They
show from a session's first reply, and an idle session shows them as of its
own last one.

The context part says how near compaction is. The bar is full at 92 %, where
Claude Code compacts on its default 400K window, and its empty part is dim gray, so the used part stands
out. The count after it is the tokens used alone, `181k`, where cship's
default set it over the model's full window. After a session's first
compaction a counter follows, gold from the third.

The session cost turns gold at $20 and red at $50, from $2 and $5. To have
the old ones back, set `warn_threshold` and `critical_threshold` under
`[cship.cost]`.

An account without a five-hour limit no longer shows `5h 0% → ?`: cship 2
fixed it.

`taste/preferences.toml` gains checks for the lines above:
`statusline_session_only / cship`, `statusline_context`'s five,
`statusline_cost`'s two, and five `gates` rows, `cship_context_bar` among
them, for each module's own `disabled` switch.

## v3.6.0

`prefix t` opens a window, in `terminal/tmux/tmux.conf`, as `c` does: `t`
is the Mac's and kitty's letter for a new tab. Both open in the pane's
directory. `t` was tmux's clock, which the bar already shows; the undo
table in `terminal/tmux/README.md` has the line that brings it back.

After the prefix, the bar's right end lists the keys worth knowing in
place of the clock, until the next key lands: `t new  ? keys` from 60
columns, and from 90 the splits, the pane arrows and zoom as well. Its
room comes off the window list, so on a narrow client with many windows
the last ones hide while the prefix is held. The text is the format
`@prefix-hint`: set it in `~/.config/tmux/local.conf` to list your own
keys, or unset it to keep the clock. `status-right-length` grows from 20
to 60 to hold it. `t`, `c`, `|` and `-` now carry notes, so `prefix ?`
lists every key the line names.

Menus and popups have rounded corners, and a menu's chosen row is the
terminal's bright cyan, named as an ANSI colour so your theme reaches it.
Arrows on a pane's border point at the active pane
(`pane-border-indicators both`), where with two panes tmux otherwise
colours half of the border they share. Each is set with `-q`, so a tmux
without the option skips the line.

`taste/preferences.toml` gains checks for the lines above:
`tmux_keys / tmux_new_window_t`, `tmux_prefix_hint`'s two,
`tmux_menus_rounded`'s three, `tmux_active_pane_arrows / tmux`, and the
`gates` rows `tmux_right_reads_hint` and `tmux_right_holds_hint`.
`narrow_status_bar / tmux_right` now pins the `status-right` that reads
the text.

## v3.5.0

tmux's bar says two more things, in `terminal/tmux/tmux.conf`. After the
prefix its left end reads `…` until the next key lands, at any width: stock
tmux shows nothing while it holds a key for itself. A zoomed window draws a
Nerd Font glyph (U+F065) after its name, since the pills show a plain name
in place of tmux's own flags and a zoomed pane hides the window's others.

The window pills also read a format of yours. Set `@window-mark` in
`~/.config/tmux/local.conf` and it is drawn before each window's name;
unset, it draws nothing. The pill's own colours are set again after it, so
a colour your format sets ends with the mark.

A message takes the whole bar. Since tmux 3.7 a message is drawn over the
status line, and with this config's colours the window list showed on
beside its text. `message-style` and `message-command-style` now carry
`fill`, which tmux has had since 3.0. A prompt tmux 3.8 draws inside a
pane, copy mode's search among them, takes that pane's whole row.

`taste/preferences.toml` gains checks for the lines above:
`tmux_prefix_shown / tmux`, `tmux_zoom_shown`'s two and
`tmux_message_covers_bar`'s two, and `narrow_status_bar / tmux` now pins
the `status-left` that carries the prefix mark.

## v3.4.0

Zed sends no crash reports and no usage metrics: `editor/zed/settings.json`
sets `telemetry.diagnostics` and `telemetry.metrics` to `false`, where
Zed's own default for both is on. To send them again, set either to `true`
in your `~/.config/zed/settings.json`.

Seven checks join `taste/preferences.toml`. `zed_local_only`'s two assert
the keys above. `caret_blink` and `paste_as_copied` assert three of kitty's
own defaults, each read from the reference kitty ships while your config
does not name it: the caret blinks as the system has it
(`cursor_blink_interval -1`) and stops after 15 idle seconds
(`cursor_stop_blinking_after`), and a URL pasted at a shell prompt is
quoted while text holding control codes asks first (`paste_actions`).
`tab_bar_shape / kitty_sole` and `kitty_sole_owned` draw `tab_bar.py`'s
left-edge card with a single tab, as a kitty with `tab_bar_min_tabs 1`
shows it. No kitty config changes.

## v3.3.1

The statusline's context bar warns at 60 % and turns critical at 85 %, up
from 40 and 70, in `prompt/cship.toml`. Since Claude Code 2.1.336 the
percentage it draws counts against the auto-compact window, 400K tokens on
a model with a 1M window, and no longer against the model's window: the old
tiers had moved from 400k and 700k tokens to 160k and 280k. The new ones
are 240k and 340k, and compaction runs near 92 %. The token label beside
the bar still names the model's window, as in `45%(181k/1000k)`; cship
builds it and offers no format for it.

## v3.3.0

Three checks join `taste/preferences.toml`. `pane_reach / tmux_appends`
fails when the `terminal-features` line in `terminal/tmux/tmux.conf` loses
its `-a`: a plain `set` there replaces tmux's built-in features, the
clipboard, focus and title it gives kitty as an xterm among them, and
leaves only the progress bar's. For that, the checker's read of a tmux
option that takes several entries opens with the entry
`(tmux's built-in entries)` until a plain `set` replaces them, so a row can
tell an append from a replacement. `zed_preview` and `zed_preview_code`,
under `nerd_font_where_glyphs_render`, assert the Markdown preview's two
font keys in `editor/zed/settings.json`, which were set and unasserted.
No config changes.

## v3.2.0

A program in a tmux pane reports its progress to kitty as it would in a
bare kitty window. `terminal/tmux/tmux.conf` adds `xterm-kitty:progressbar`
to `terminal-features`, a feature tmux does not detect in kitty, so tmux
3.7 and later pass a pane's OSC 9;4 report on: kitty draws it as the bar in
the window and, on macOS, the Dock icon's progress. Older tmux ignores the line. A running server takes it at
C-Space r, but a client takes its features as it attaches: one already
attached gets it at its next attach. `pane_reach` in
`taste/preferences.toml` asserts it, and the tmux page says so.

`editor/zed/settings.json` states `git.date_format` at `locale`, Zed's
default, so its git dates keep the system's clock, 12-hour where it is set
so (`clock_12h`). Mermaid diagrams in the Markdown preview label in the
preview's text face, FiraCode Nerd Font, where they took the UI font:
`mermaid_font_family`, asserted under `nerd_font_where_glyphs_render`, and
named on the Zed page. Zed reads both as the file changes.

## v3.1.0

An audit of the kitty piece, chiefly the tab bar's drawer,
`terminal/kitty/tab_bar.py`.

A shell at its prompt four names deep, which kitty's zsh integration titles
`…/` and the path's last three, now shows its directory's name, or `❯`
under a label, where it showed the shortened path. Text is measured by
drawing it on kitty's own screen, as the bar draws it: a flag or a skin
tone no longer leaves its row two cells short, nor does a title or name
that opens with a skin tone or a dakuten, or a cell kitty widens for a
variation selector or a Thai vowel leave a row a cell out or hide a
strip's active tab; an accent is drawn; and a control character in a
title no longer scrolls a strip away. A long title is measured only as far
as the bar shows it, and not again until it changes.

The strip is planned whole once a redraw, so what kitty measures is what
is drawn. The columns the active tab leaves go back to the inactive tabs,
evenly, then to a bell or a status that had no cell, then to titles, and
none is left idle while a tab could use it. An inactive title keeps five
cells where the strip has them, its group's label giving way first; marks
stand without a title; and a tab with no cell for its status says it by
its index's colour, a status beside the bell included. The bell is as wide
as `bell_on_tab` draws it, and with none set a tab that rang has no blank
cell. Beside kitty's own tab the strip keeps to the columns that tab
leaves, so kitty no longer draws its ellipsis over the plus, and the tab a
dragged window is over is drawn active. Where the tabs at their fewest do
not fit, the strip is those that do before kitty's ellipsis, where a tab
drawn past the edge read as another's number.

Neighbouring groups no longer share a hue: a directory takes the next of
the three where the group beside it has its own. A finished program's
glyph is `#ebdbb2`, further from a working one's. With a row a tab and
none over, the card gives up its top edge and two more tabs fit; in a
window under six columns, where kitty's bar is the whole window, it is
drawn bare. An account with no `organization_name` has no dot, where it had
purple. A tab's account is asked once in five seconds, as whether it is
behind ssh is, so a launcher that execs into `claude` shows its dot at a
redraw a few seconds later.

A shell's report the drawer cannot read, holding a byte that is not UTF-8
or a URL Python cannot parse, counts as no report, and such a name read
from a process on Linux takes its colour by its bytes. Where the drawer
fails all the same, kitty draws each tab it failed on in its own style, and
no tab is drawn from an earlier redraw.

`terminal/kitty/kitty.conf` maps cmd+shift+b to `clear_bell_indicators`,
which clears every tab's bell. A clicked `path:line` opens in the directory
the shell last reported (`--cwd=last_reported` in
`terminal/kitty/open-actions.conf`), not the newest foreground process's,
and a path holding `+` or `@` is a link whole: `src/routes/+page.svelte:12`,
`node_modules/@sveltejs/kit/index.js:10:5`, and `@sveltejs/kit/index.js:10:5`
at a word's start. A diff's `+` or `-` before a path is no part of it. The
Kotlin compiler's `e: file:///…/Foo.kt:12:5` opens at its line.

`terminal/kitty/install.sh` refuses, changing nothing, where kitty reads, or
would read, a config other than `~/.config/kitty`'s: `KITTY_CONFIG_DIRECTORY`
naming another directory or a relative one, a relative `XDG_CONFIG_HOME` or
a `kitty.conf` found under one, or, where `~/.config/kitty` holds none, under
`~/Library/Preferences` on macOS or an `XDG_CONFIG_DIRS` entry, each path
read as kitty reads it. Its last line asks for two reloads, since a kitty
that drew the earlier tab bar draws it through the first.

A download of any piece's `install.sh`, or of `macos/apply.sh`, cut short
runs none of it.

`taste/preferences.toml` asserts what the drawer draws and where a click
lands, and its rows fail when kitty moves what the drawer leans on: each
name of kitty's the drawer and `taste/kitty-tabs-probe.py` import, each
attribute and option they use, and a fingerprint of each function of
kitty's the probe copies. The probe lays a bar out as kitty 0.51.1 does and
reads a window's foreground command and account from real processes. In
`taste/pref-check.py`, a row wanting every entry to hold a text fails on no
entries, and `--prove` holds a drawer's row proved only where it goes red
on kitty's own drawer as well as on an emptied one. The README says what
puts an account's dot on a tab, and which of the bar's colours a theme does
not move.

## v3.0.3

The cursor trail glides on a long jump: `terminal/kitty/kitty.conf` sets
`cursor_trail_decay 0.3 0.6`. A trail takes the same time however far the
caret jumps, so under kitty's `0.1 0.4` a jump across a line or between
tabs flashed. `caret_motion` in `taste/preferences.toml` asserts it.

## v3.0.2

kitty asks before a close only when it would end a running program:
`terminal/kitty/kitty.conf` drops `confirm_os_window_close 2`, so kitty's
default of -1 applies, which counts only the windows shell integration
does not mark as at a prompt. Closing two idle windows no longer asks;
closing one running program now does. `close_confirmation` in
`taste/preferences.toml` asserts it.

The cursor trail's decay is kitty's own, `0.1 0.4`, written out so its row
reads it; the sweep is a little longer than under `0.08 0.25`.

Evidence in `taste/preferences.toml` and comments in `taste/pref-check.py`
cite kitty 0.51.1 and rootshell 1.0.16. No reader changes.

## v3.0.1

`terminal/kitty/tab_bar.py` reads a tab's `CSHIP_ACCOUNT` from the command
the shell started there, the foreground group's leader. It had read the
lowest process id in the group, which becomes a helper process once ids
wrap, and a helper need not carry the variable: the account colour went
out on a long-lived session.

## v3.0.0

kitty's tab bar is drawn by a drawer, `terminal/kitty/tab_bar.py`, which
kitty loads from `~/.config/kitty/tab_bar.py` (`tab_bar_style custom`). The
slanted powerline bar and its title template are gone.

- Along the bottom, each tab is a soft pill holding its number and its
  directory's name; the active one adds what runs there. With `tab_bar_edge
  left` and `tab_title_max_lines 3` in your `local.conf`, each tab is a
  rounded card of two lines, and a bar that fills joins the cards into a
  panel, then drops to a line a tab. The kitty page has both.
- A tab is named by the directory its shell last reported, and cmd+t opens
  there too (`launch --type=tab --cwd=last_reported`, where it was
  `--cwd=oldest`): a program's helper processes no longer rename the tab
  or move where a new one starts.
- The drawer finds your home when it draws, so no file holds it:
  `bin/bootstrap` and `terminal/kitty/install.sh` no longer write
  `tab-title.conf`, `kitty.conf` no longer reads it, and the awk script
  that wrote it is removed. A `tab-title.conf` an earlier
  release wrote, in `~/.config/kitty` or `~/.config/kitty/preen`, does
  nothing now: delete it.
- `terminal/kitty/install.sh` copies `tab_bar.py` to `~/.config/kitty`, the
  one place kitty reads it, only where you have none of your own.
- `taste/pref-check.py` gains the `kittytabs` reader, which runs the deployed
  drawer in kitty's own Python (`kitty +runpy`, which opens no window) through
  `taste/kitty-tabs-probe.py`, and `taste/preferences.toml` reads the tab's
  name, bell, program status and each form of the bar off what it draws. Two
  ceilings join it: a vertical bar does not scroll, and a horizontal one has
  one row.

`terminal/kitty/kitty.conf`, swept at kitty 0.51.0, also gains three
behaviours, each with rows in `taste/preferences.toml`:

- The caret glides to where a jump lands: `cursor_trail 200`, with a 4-cell
  threshold and a faster decay. The value is a dwell in milliseconds at the
  new cell, so a cursor a TUI keeps moving draws no trail.
- A command that ran 30 s or more and ends out of view, in an inactive tab
  or a covered window, rings the bell: `notify_on_cmd_finish invisible 30
  bell`. The speaker is off, so the bell is the tab's symbol.
- That symbol is a plain Nerd Font glyph, U+F0F3, like the ones kitty draws
  program status in, in place of the emoji kitty ships (`bell_on_tab`).

The kitty page's "What changes" table lists these with their undo lines.

## v2.6.1

`taste/preferences.toml`'s note on mise's per-prompt hook carries mise
2026.11.9's figures: 8.5 ms for `mise hook-env`, against 16.0 and 16.5 ms
under its `hook_env.chpwd_only` and `hook_env.cache_ttl` settings, so
removing the hook stays the cheaper way. No setting changes.

## v2.6.0

`taste/preferences.toml` gates Zed's Display P3 switch (`use_display_p3`,
new in Zed 1.26) off, beside kitty's colourspace: the palette's hexes are
sRGB, and P3 shifts every one.

`taste/pref-check.py`'s live Obsidian read gains `uri.callbacks`, the app's
own answer for URI callbacks. Obsidian 1.15 keeps that switch per device,
so the vault's `uriCallbacks` key no longer decides it.

`shell/atuin/config.toml` takes the comments of atuin 18.24.8's config
template. No setting changes.

## v2.5.3

The comment in `prompt/cship.toml` on the usage-limits fetch says what the
day-long ttl bounds: one fetch per new session and one a day in a session
that outlives it, since the cache is one file per session id. No setting
changes.

## v2.5.2

`prompt/cship.toml` refetches the usage limits over OAuth once a day, where
it refetched hourly. Nothing on the statusline renders from that fetch, and
each failed one stalls a render for two seconds.

## v2.5.1

`taste/zcap.sh` starts its zsh in HOME, where login(1) starts a shell, not
in the directory it was run from, and refuses a HOME that is not a
directory. Run in or under a directory whose mise config awaited trust, it
captured mise's warning, and every live zsh row of `taste/pref-check.py`
failed.

## v2.5.0

`taste/pref-check.py` reads an IntelliJ IDEA option that holds a set or
list, as a font's OpenType features do, as its entries, with
`accumulate`. Such an option read without it, or an option holding
anything else, is an error, where it read as unset.
`taste/preferences.toml`'s `editor_theme` row no longer carves out IDEA,
whose theme is now Gruvbox Light Hard like the other editors'.

## v2.4.1

`taste/preferences.toml`'s program-status row names the tmux releases that
drop a bare OSC 7501 report, 3.8 and 3.6a, where it named all of tmux.

## v2.4.0

kitty, at 0.50: cmd+q's session save keeps each window's size and position,
so a window returns where it was quit, and a logout, restart or shutdown
saves every window with its scrollback, restored once at the next launch
(`restore_session_after_logout`; on Linux only where the desktop's Inhibit
portal reports the session ending; kitty's docs say any process running as
you can read that saved state until then). The tab title shows a glyph
while a program reports it is working, waiting on you, done or failed
(OSC 7501), and names the directory of the command a tab runs rather than
of its newest child process; cmd+t opens a tab there. cmd+q and cmd+t hold
under a non-Latin keyboard layout. The scrollback pager opens on the screen
it was called from, a click on a directory goes to a tab already there, a
cmd-hover shows the link's address beside the pointer, and a window
without focus keeps the underline caret. `taste/preferences.toml` pins
each, with two new gates, `disable_ligatures` and `macos_colorspace`, and
a row holding `open_url_with` at `default`, which sends a link no
open-action claims to the system's opener.

`terminal/kitty/install.sh` names a map of yours above the include that
carries `--allow-fallback` as losing to this config's, as it does one
without.

## v2.3.0

tmux's status bar shows only the windows to a client under 60 columns wide,
a phone's: the session name, the save mark and the clock drop out there,
while a wide client on the same session keeps them. A copy in tmux reaches a
terminal over mosh: mosh-server drops a clipboard write without the `c`
selection, which tmux leaves empty, so an `Ms` override supplies it. A
tmux-thumbs pick goes to the attached terminal as a clipboard write as well
as to `pbcopy`. `taste/preferences.toml` pins all three.

`taste/pref-check.py` reads two more formats: `rootshellconf`, the iOS
terminal rootshell's settings file, and `promptrc`, its prompt's subset of
Starship's TOML.

## v2.2.7

v2.2.6's notes are corrected: before it, `macos/apply.sh` under a `HOME`
ending in `/` missed a symlinked directory only when `XDG_STATE_HOME` did
not start with `HOME` as spelled and then `/`, not always.

## v2.2.6

`macos/apply.sh` refuses a symlinked directory between `~` and its restore
script also when `HOME` ends in `/` and `XDG_STATE_HOME` names a directory
under it that does not start with `HOME` as spelled and then `/`, as
`/Users/me/.local/state` beside a `HOME` of `/Users/me/`.
`gh/install.sh --help` pairs `GH_CONFIG_DIR` and `XDG_CONFIG_HOME` each with
its directory, as its page does. v2.2.2's notes name the four refusals they
count.

## v2.2.5

`macos/apply.sh --help` says it refuses a symlinked directory between `~` and
its restore script, as its page does, not anywhere on the way there. The gh
page's refusal of `GH_CONFIG_DIR` and `XDG_CONFIG_HOME` says which directory
goes with which.

## v2.2.4

gh's installer no longer refuses `GH_CONFIG_DIR=~/.config/gh`
beside an `XDG_CONFIG_HOME` naming another directory, since gh
then reads `~/.config/gh`. `macos/apply.sh --help` names each of
its refusals, as its page does.

## v2.2.3

v2.2.2's notes are corrected: gh's `--help` left out four refusals, not one.

## v2.2.2

`gh/install.sh --help` says "among them" of its refusals, as its page does,
not "all of them". It left out four about the shared library it loads: one
it cannot fetch, one that is not that library, one cut off, and another
release's.

## v2.2.1

The piece pages' lists of refusals say "among them", as each installer's
`--help` does, since none was complete, and sentences their installers
contradicted are corrected. `preen doctor` no longer prints bash 3.2's
occasional `child setpgid … Operation not permitted`.

## v2.2.0

`taste/pref-check.py` fails a zsh `setopt` or `unsetopt` row matched with
`want_contains`, `want_all_contain` or `want_any_contain`, saying why: a
negated option holds its name, as `NO_GLOB_DOTS` holds `GLOB_DOTS`, so a
row wanting `GLOB_DOTS` passed a file that says `setopt NO_GLOB_DOTS`. Match
such a row with `want_any` or `want_absent` instead.

`preen doctor`, `--taste` included, colours ok, FAIL and warn only on a
terminal; piped or logged, it prints the bare words. `preen apply` refuses
to run from a linked git worktree, whose links would dangle once the
worktree went: run it from the main checkout.

The tmux piece parses your file on a server whose socket sits under
`TMPDIR`, not `/tmp` alone. It uses `/tmp` when `TMPDIR` is unset, when the
socket's path under `TMPDIR` would pass 103 bytes, the longest that starts a
server on macOS, or when no server starts under `TMPDIR`.

The pieces' pages are shorter. Only the setup's page, `bin/README.md`, now
says what the kitty, shell, tmux, git, Zed and Sublime Text installers do
after `bin/bootstrap`: find their files linked into the clone, say so and
write nothing. `prompt/cship.toml`'s comments drop the measurements behind
its widths; no setting changed.

## v2.1.0

Zed's editor text takes Fira Code's dotted zero and oldstyle figures, as
kitty's does: `buffer_font_features` names `zero` and `onum` beside `calt`,
and `taste/` checks all three in Zed, where it had recorded the figures as
out of reach. Fira Code's own zero is slashed and its `zero` feature dots
it, so the pages say dotted where they said slashed; kitty, which sets the
feature, has drawn a dotted zero all along.

Zed's terminal takes the same three. With no `terminal.font_features`, Zed
turns its terminal's ligatures off, so it drew none, with a slashed zero and
lining figures; `taste/` checks all three there too.

`dlig` leaves Zed's and Sublime Text's settings: Fira Code has no such
feature, so neither drew a discretionary ligature, and their pages no longer
claim one.

## v2.0.0

The author's preferences, as checks, move to `taste/`, with a page of their
own: `preferences.toml` from the top level, and `pref-check.py`,
`pref-check.sh` and `zcap.sh` from `bin/lib/`, which is gone. Taking one
piece never needed them, and `preen doctor --taste` finds them in the new
place; a script of yours that named the old paths needs the new ones.

The README is a table of the pieces, each linked to its page, which gives
its install line; the statusline's stays on the README too. What bootstrap
does and finds in the way, the doctor, how `manifest.tsv` drives install
and check, what changes under the
whole setup, updating and leaving move to `bin/README.md`. There, What
changes adds the starship prompt, and Leaving now recreates a symlink of
yours a run replaced and keeps what an application wrote to a copied file.
Each piece's page stands alone: kitty's gains What changes,
the shell's lists its own, and each Leaving reads a file the run called
`unchanged` as the setup's bytes, which can go unless the file was yours
before. The statusline's Leaving deletes the `settings.json` backup, older
than what Claude Code wrote since, rather than moving it back, and removes
a `cship.toml` or `starship.toml` the run copied where you had none. Notes
for a setup taken before v1.0.0 leave the pages;
[v1.3.0's README](https://github.com/gati3478/preen/blob/v1.3.0/README.md)
keeps them.

A dry run's plan says what the run will do to your home, from the decision
the run acts on: `copied`, `unchanged`, `updated (an earlier copy)`,
`backed up, then replaced`, or `left alone` with the reason, as in
`left alone (yours)`, where the plan used to state the rule, "copied if
absent or an earlier copy". kitty's plan also names each setting of yours
above the include line that this config makes again, and so overrides. An
include of kitty's config spelled another way, `./preen/kitty.conf` or the
full path, is now the line already there, where the kitty piece used to
append a second one that kitty names a bad line at every launch. The statusline's plan says what becomes of
`~/.claude/settings.json`, also where Claude Code is not installed yet, and
its dry run stops, as a real run does, on a `cship.toml` source it cannot
tailor. The kitty and shell pieces and `bin/bootstrap` look for a tool where
the shell piece's zshenv puts one, `~/.local/bin`, `/opt/homebrew/bin` and
`/usr/local/bin`, as well as on PATH, so `$EDITOR` and a click's editor are
named as they will be found. The kitty piece's own `tab-title.conf`, written
for another home, now reads `updated`.

The comments in `terminal/kitty/kitty.conf`, `shell/`'s zshenv and inputrc,
`prompt/starship.toml` and `editor/zed/settings.json` keep each line's
reason and drop the measurements behind it; no setting changed.

## v1.3.0

`preen doctor` gains a reader, `lsopen`, that asks LaunchServices for a
content type's default app, whether a handler-table entry pins the type or
LaunchServices ranks the app first. A reader that asks git, gh, ssh or
osascript fails its own row when the tool hangs past its timeout; a hang in
git, gh or ssh used to crash the preference checks and lose every row after
it.

## v1.2.0

A file clicked in kitty opens in Sublime Text, at its line when the link
carries one: `terminal/kitty/open-actions.conf` launches `subl`, and
`kitty.conf` adds `exe_search_path +/opt/homebrew/bin`, so kitty finds it
without a login shell's startup files. `shell/`'s zshenv sets `$EDITOR` to
`subl -w`, still nano over ssh or without Sublime Text; the kitty and shell
installers and `bin/bootstrap` look for `subl` where they looked for `zed`.
`preen doctor` asserts the new line, and its handler-table reader also
reads an entry LaunchServices keys by file extension.

## v1.1.1

`preen doctor --quiet` leaves a ceiling that waits on a manual re-check to
the full run, and folds the rows a host skipped, because ssh could not reach
it, into one warn naming that host. The comments in
`terminal/kitty/kitty.conf`, `editor/zed/settings.json` and Sublime's colour
scheme keep each line's reason and drop the method behind it, and
`preferences.toml`'s header names the `value` and `why` it carries beside
its checks; no setting changed.

## v1.1.0

`shell/`'s zshenv points rg at `~/.config/ripgrep/config` only where
`RIPGREP_CONFIG_PATH` is unset, so a variable of your own wins in the shell
as it already did in the installer; the installer's `--help` names more of
the refusals it makes before the first write.
`terminal/tmux/` drops its `xterm-kitty` true-colour override, which kitty's
own terminfo makes redundant. An installer run from its install line
fetches `lib/shipped`, the list that tells an earlier copy of the setup's
from your edit, only when a file is already where it would copy one.
`editor/sublime/` drops `remember_open_files`, which `hot_exit` at
Sublime's default makes redundant, and writes
`trim_trailing_white_space_on_save` and `open_files_in_new_window` as the
strings Build 4215 documents, `"all"` and `"never"`. `preen doctor` asks
atuin which config it reads, and fails when that is not the deployed one,
as with a `~/.atuin/config.toml`; it asserts kitty's scrollbar, shown while
scrolled, against kitty's own default; and a `[surfaces]` version command
given a `host` runs on that machine over ssh. A `host`, a target's too, now
starts with a letter or digit, so ssh never reads one as an option.

## v1.0.2

The front page says what each piece writes beyond its wiring, what an
update keeps, and what the setup changes, in fewer words; the
exceptions stay on each piece's page. `shell/` copies atuin's config as
atuin 18.24's template, with the same three settings set. `preen doctor`'s
`[surfaces]` version check reads a Homebrew revision, git `2.56.0_1`, as
the release it rebuilds rather than as a new version.

## v1.0.1

The front page gives every piece past the statusline its install line
alone, each linked to its page, which keeps the piece's dry run; what taking
the setup changes, and the map of the repository, come a screen sooner.
Under Updating, the note on a linked Zed `settings.json` says what made the
link: a bootstrap from before Zed's settings moved to
`global_settings.json`.

## v1.0.0

The first release. Each piece installs with one command, makes every refusal
before its first write, and updates when you run its line from its page
again:

- `prompt/`: Claude Code's statusline, drawn by cship, and starship's prompt
  if you want it;
- `terminal/kitty/` and `terminal/tmux/`;
- `shell/`: zsh and readline, and a hushlogin and atuin's, bat's,
  ripgrep's and ncdu's configs where you have none of your own;
- `git/` and `gh/`;
- `editor/zed/` and `editor/sublime/`, each a layer beneath your own
  settings;
- `macos/apply.sh`: System Settings values, with a script that puts yours
  back.

Or take the whole setup: `bin/bootstrap` deploys every row of
`manifest.tsv`, and `bin/preen doctor` reads each back.
