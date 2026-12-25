# tmux · Gruvbox Dark Hard

The author's tmux, the one that holds a session over ssh. The prefix is
C-Space; `|` and `-` split the window in the pane's own directory; the mouse
selects, resizes, scrolls and copies; copy mode takes vi keys, and `y` copies
to the clipboard through `pbcopy`; windows and panes count from 1, and the
windows renumber when one closes; the history holds 200,000 lines; tmux is
told the terminal has true colour and undercurl, and lets kitty's graphics
and a program's progress reports through. The status bar is Gruvbox Dark
Hard, its colours written into `tmux.conf` literally, and a client under 60
columns wide — a phone — sees only the windows on it. After the prefix the
bar's left end reads `…` until the next key lands, a zoomed window carries
a glyph after its name, and a message takes the whole bar while it shows.
A window in your home directory is named `~`, and one running an editor, a
pager, `ssh` or another program the config lists carries that program's
glyph before its name. The wheel scrolls a pager or a manual page, which
tmux's own wheel leaves still from 3.6 and takes into copy mode before.
The active pane's border is
aqua, and gold while the pane is in copy mode; a copy shows `Copied:` and
its first words on the bar. C-Space x closes a pane at its shell prompt
without asking, and asks where a program runs, by its name, or where the
shell has a job in the background or a stopped editor: `ps` is asked which process
group holds the pane's terminal, and `pgrep` whether the shell has a child.
A shell builtin running in the foreground, `read` or a loop, is not seen.
Where
[tpm](https://github.com/tmux-plugins/tpm) is installed, tmux-resurrect and
tmux-continuum are set to save the sessions every ten minutes and restore
them when tmux starts. The bar's right end carries a save mark, green while
tmux-continuum starts its saves on time; it turns red, with `saves stopped`
from 60 columns, once none has started for 25 minutes of your stay, and on
a narrower client only the red mark shows. tmux-continuum saves only where
one tmux server runs: a server started beside another shows the red mark,
and a reload made while a second one is up says so on the bar. The saves are
files on disk, and they hold what
every pane shows, its scrollback included; [Leaving](#leaving) says where.
Where [tmux-fingers](https://github.com/Morantron/tmux-fingers) is
installed, C-Space then Space letters each URL, path and hash on screen, and
a letter copies one, through `pbcopy` and to the terminal tmux runs in, as a
clipboard write; without it the key says how to get it. Take it alone: the installer fetches the installer library
the pieces share from this repository, and nothing it installs points back
here.

## What it takes over

The installer appends one line to your tmux config:

```
source-file -q ~/.config/tmux/preen/tmux.conf
```

tmux reads both of its own files when both are there, `~/.tmux.conf` first,
then `~/.config/tmux/tmux.conf`. tpm, which installs and starts the plugins,
reads only one of them for the plugin list — `~/.config/tmux/tmux.conf` when
it is there, else `~/.tmux.conf` — and the files that one sources. So the line
goes in `~/.config/tmux/tmux.conf` when it is there, else in `~/.tmux.conf`;
with neither, a new `~/.config/tmux/tmux.conf` holds it alone. The run says
which, and why.

The line reads a whole config in place, so it wins over every line above it
in your file that sets the same thing: the prefix, the bindings it makes and
the ones it removes, the options, the status bar. A line below it runs after
it and wins.

- **tpm of your own.** A line of your files that starts a tpm is named by the
  run and left alone. This config points tpm at `~/.config/tmux/plugins` and
  starts the one there: with yours started above the line, C-Space I
  installs your plugins and this config's alike into that directory.
- **A symlinked tmux config** — stow's layout, a dotfiles repository's — is
  refused, with the line to add in the file it points at; once that file
  holds it, a re-run says `already there`.
- **`XDG_CONFIG_HOME`** naming a directory other than `~/.config` is refused.
  tmux then reads `$XDG_CONFIG_HOME/tmux/tmux.conf` too, between its two
  files, and every path this config names is under `~/.config/tmux`.

## What you need

**Required**

- **tmux**, measured with 3.8 on macOS and 3.4 on Ubuntu 24.04. Not found,
  the installer says so and installs anyway; the file is read when a tmux
  server starts. Without tmux the run cannot ask tmux to parse your file, and
  checks only that its last line does not end in a backslash. tmux before
  3.8 has no `theme`, before 3.7 passes no progress report on, and before
  3.6 has no copy-mode scrollbar; it skips those lines without a word. 3.6
  to 3.7c draw the scrollbar beside the text, narrowing the pane while in
  copy mode.

**Optional**

- **tpm** at `~/.config/tmux/plugins/tpm`, for the plugins the config lists:
  tmux-resurrect and tmux-continuum. The config starts it only
  where it is there, so without it nothing errors and the plugins are simply
  not loaded. To add it, clone it there, then press C-Space I inside tmux,
  which installs the plugins:

  ```sh
  git clone https://github.com/tmux-plugins/tpm ~/.config/tmux/plugins/tpm
  ```

- **tmux-fingers**, for C-Space Space: `brew install tmux-fingers`, or its
  binary from its releases page anywhere on the `PATH` the tmux server
  started with, then C-Space r. It is one program, not a tpm plugin.

- **A Nerd Font** in the terminal you attach from: the mark after a zoomed
  window's name (U+F065), the save mark on the bar (U+F0C7) and the glyph
  before the name of a window running a listed program are its glyphs, and another font draws its missing-glyph
  box there. Nothing else in the config needs one. tmux reads a program's
  name off its process, so one that is a script (macOS's `man`, `brew`,
  `gradle`) reads as what runs it and draws no glyph of its own.

- **pbcopy**, macOS's, which `y` in copy mode and a mouse drag pipe the
  selection to. Without it — over ssh to Linux, say — the selection still
  reaches tmux's paste buffer, which C-Space ] pastes, and tmux still sends it
  to the terminal as a clipboard write (`set-clipboard on`), which the
  terminal may keep or ignore.

The installer names each it did not find.

## Install

The plan, writing nothing:

```sh
curl -fsSL https://raw.githubusercontent.com/gati3478/preen/v3.7.0/terminal/tmux/install.sh | bash -s -- --dry-run
```

To install:

```sh
curl -fsSL https://raw.githubusercontent.com/gati3478/preen/v3.7.0/terminal/tmux/install.sh | bash
```

Or from a clone, `./terminal/tmux/install.sh`. It asks nothing. The plan for
an empty home:

```
== will touch ==
~/.config                                  the directory configs live under, created
~/.config/tmux                             tmux's config directory, created
~/.config/tmux/preen                       this config's own directory, created
~/.config/tmux/preen/tmux.conf             the config — copied
~/.config/tmux/tmux.conf                   created: source-file -q ~/.config/tmux/preen/tmux.conf
```

Each line says what this run does to your home: a file of yours without the
line reads `one line appended: <line>`.

It

1. looks for tmux, tpm and pbcopy, and names any line of your tmux files that
   starts a tpm of its own. None of them stops it; it runs tmux only to ask
   its version and to parse files, never to start a session;
2. copies `tmux.conf` into `~/.config/tmux/preen/`, a different file there
   first backed up beside itself as `tmux.conf.unpreened.<timestamp>`, an
   earlier copy this setup shipped replaced without one;
3. appends `source-file -q ~/.config/tmux/preen/tmux.conf` to the file named
   above, once. Nothing else in your file changes, but a last line with no
   newline gets one. The append is last, so a run that stops earlier leaves
   no line pointing at nothing.

A re-run with nothing changed rewrites nothing and takes no backup.

Every refusal comes before the first write, and a dry run makes each one.
Among them, a symlinked `~/.config`, `~/.config/tmux` or `preen/` is
refused, since the copy would land wherever it points, and so is a symlinked
tmux config without the line. So is a file that would not read the appended
line as a command of its own: one whose last line ends in a backslash, or,
where tmux is installed, one tmux cannot parse, which it reads none of now,
or one whose open quote would take the line into a command above. That parse
runs nothing in the file: `source-file -n`, on a server of the run's own,
stopped when the run ends. Only a write the system then fails, to a file
flagged immutable say, stops a run part way.

## Updating

Run the install line from this page again: it names the newest release.
From a clone, `git pull`, then `./terminal/tmux/install.sh`. An earlier copy
this setup shipped comes back `updated`, with no backup; one you edited is
backed up beside itself first.
A line of yours belongs in `~/.config/tmux/local.conf`, or below the
appended line (Your overrides).

## Your overrides

A line of yours below the appended line runs after this config and wins.

`~/.config/tmux/local.conf` is yours too, and nothing here writes it. A
format set there as `@window-mark` is drawn before each window's name in the
bar, for a mark of your own. The
copy reads it at its end, just before it starts tpm, so a line there wins
over this config and, unlike a line below the appended one, reaches the
plugins: a plugin reads its options when tpm starts it. Measured with a
plugin's key option: set in `local.conf`, the plugin took the new key; set
below the appended line, the option was set and the plugin had already taken
its own. tmux-fingers reads its options at the same point. A `set -g @plugin` line goes in your own file instead, above or below
the appended line: tpm reads the plugin list from that file and the files it
sources, and `local.conf` is one file further down.

Never put the appended line itself in `local.conf`: the two would read each
other, and tmux 3.7c stops at `too many nested files` while tmux 3.4's
server spins at full CPU instead of starting.

## What changes

The choices felt at once, each with the lines that undo it in
`~/.config/tmux/local.conf`. Each undo was measured on tmux 3.8 and 3.4, and
puts back its row's keys and options as a server started with no config has
them, down to the note C-b ? shows for a key. Such a server's copy mode is
vi when `VISUAL`, else `EDITOR`, names a vi as it starts — `vim`, `nvim` —
and there the undo of vi keys leaves out `setw -g mode-keys emacs`. From
tmux 3.8 such a server has the mouse on too, so there the mouse row changes
nothing, and its undo turns the mouse off. Before 3.8 tmux neither
underlines the active window nor has a theme of its own, and before 3.6 it
has no scrollbar, so those rows change nothing there. The last five rows'
undo lines were measured on 3.8 alone, but for the wheel row's second line,
which acts only before 3.6 and was measured on 3.4: it puts back the bind
tmux had from 3.2 to 3.5, where it is one.

| What you notice | Undo |
| --- | --- |
| the prefix is C-Space, and C-b does nothing | `set -g prefix C-b`<br>`bind -N "Send the prefix key" C-b send-prefix`<br>`unbind C-Space` |
| `"` and `%` split nothing; `\|` splits side by side and `-` top to bottom, and `c` and `t` open a window, in the pane's directory; `t` shows no clock | `bind -N "Split window vertically" '"' split-window`<br>`bind -N "Split window horizontally" % split-window -h`<br>`bind -N "Delete the most recent paste buffer" - delete-buffer`<br>`unbind \|`<br>`bind -N "Create a new window" c new-window`<br>`bind -N "Show a clock" t clock-mode` |
| tmux takes the mouse: a click selects a pane, a drag on a border resizes it, the wheel scrolls back, a drag in a pane selects and copies (`mouse on`, tmux's own default from 3.8) | `set -g mouse off` |
| copy mode takes vi keys: `v` starts a selection and `y` copies it | `setw -g mode-keys emacs`<br>`bind -T copy-mode-vi v send-keys -X rectangle-toggle` |
| windows and panes count from 1 | `set -g base-index 0`<br>`setw -g pane-base-index 0` |
| `y` and a mouse drag in copy mode pipe the selection to `pbcopy` | `unbind -T copy-mode-vi y`<br>`bind -T copy-mode-vi MouseDragEnd1Pane send-keys -X copy-pipe-and-cancel` |
| tmux's own colours — menus, the clock, copy-mode matches — are the terminal's, not tmux's built-in theme | `set -gq theme detect` |
| the active window's name is not underlined | `setw -gu window-status-current-style` |
| copy mode shows a scrollbar at the pane's right edge | `set -gq pane-scrollbars off` |
| after the prefix, on a client 60 columns or wider, the bar's right end lists a few keys in place of the clock until the next key lands | `set -gu @prefix-hint` |
| menus and popups have rounded corners, and a menu's chosen row is the terminal's bright cyan | `set -gqu menu-border-lines`<br>`set -gqu popup-border-lines`<br>`set -gqu menu-selected-style` |
| arrows on a pane's border point at the active pane | `setw -gqu pane-border-indicators` |
| C-Space x and C-Space & close a pane or a window at once where every shell in it is at its prompt, and ask, in words, where a program runs | `bind -N "Kill the active pane" x confirm-before -p "kill-pane #P? (y/n)" kill-pane`<br>`bind -N "Kill current window" & confirm-before -p "kill-window #W? (y/n)" kill-window` |
| C-Space w lists each window as the bar draws it: its mark, its name, its zoom | `bind -N "Choose a window from a list" w choose-tree -Zw` |
| C-Space Space copies by hint letters, or says tmux-fingers is missing; tmux's own steps through the pane layouts | `bind -N "Select next layout" Space next-layout` |
| the wheel sends arrow keys to a full-screen program that does not read the mouse | `bind -n WheelUpPane if -F "#{\|\|:#{alternate_on},#{pane_in_mode},#{mouse_any_flag}}" { send-keys -M } { copy-mode -e }`<br>`if -F "#{m/r:^(2[.]\|3[.][0-5][^0-9]),#{version}x}" 'bind -n WheelUpPane if -F "#{\|\|:#{pane_in_mode},#{mouse_any_flag}}" { send-keys -M } { copy-mode -e }'`<br>`unbind -n WheelDownPane` |
| a window running a listed program carries its glyph before its name | `set -gu @glyph` |

A tmux server keeps what it read until it stops, and reading the config again
does not take back a line you deleted; the undo lines above unbind and reset
explicitly, so C-Space r — which reads `~/.tmux.conf` and
`~/.config/tmux/tmux.conf` again — applies them to the server you have.

## Leaving

1. Delete the appended line, `source-file -q ~/.config/tmux/preen/tmux.conf`,
   from the file the run named, `~/.config/tmux/tmux.conf` or
   `~/.tmux.conf`. Where that line is all the file holds, delete the file.
2. Delete `~/.config/tmux/preen/`. `~/.config/tmux/local.conf` is yours: keep
   it, or delete it if it only held lines for this config.
3. Where you added tpm, it and the plugins it installed are in
   `~/.config/tmux/plugins/`, which can go with them.
4. A running tmux server keeps this config until it stops: `tmux kill-server`
   stops it, and every session in it.
5. tmux-resurrect saves to `~/.tmux/resurrect/` where that directory is
   there, else to `$XDG_DATA_HOME/tmux/resurrect/`, or to
   `~/.local/share/tmux/resurrect/` with `XDG_DATA_HOME` unset: the
   sessions' layout, in `tmux_resurrect_<time>.txt` files, and what every
   pane showed, scrollback included, in `pane_contents.tar.gz`. Once the
   server has stopped — a running one saves again — delete them, or the
   whole directory if no tmux-resurrect of your own saves to it.

A backup the run took sits in `~/.config/tmux/preen/` beside the copy, as
`tmux.conf.unpreened.<timestamp>`, your edits included: keep it before you
delete that directory, if you want them.

## License

MIT
