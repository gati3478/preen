# shellcheck shell=bash
# The half the drop-in installers here share: where a piece's files come from,
# what stops a run, how the files are placed, and what the run says before it
# writes and as it does. It is sourced by a piece's install.sh and never run
# on its own; everything particular to a piece — what it probes for, what it
# asks, what it wires — stays there, and nothing below knows what is being
# installed.
#
# The caller sets before sourcing:
#   SOURCE_URL  where this piece's files are, mirror or local tree
#   SELF_DIR    the directory holding the caller, empty when it was piped in
#   WORK        a temp directory the caller owns and removes
#   ROOT_URL    the root SOURCE_URL is under, mirror or local tree
#   PIECE       this piece's path under that root
# A dry run is the plan: a caller prints it with show_plan and stops there,
# so nothing below has a second, pretend path.
#
# The line below is the marker a caller greps for before it sources this file;
# it names this release, which must be the caller's, and it is matched whole,
# so nothing may join it.
#
# shellcheck disable=SC2034  # PREEN_INSTALL_LIB, INTERACTIVE and ORIGIN are read by the caller that sources this, which shellcheck cannot see from here
PREEN_INSTALL_LIB=v3.3.1

STAMP="$(date +%Y%m%d-%H%M%S)"   # one per run, so a run's backups sort together
SHIPPED=""   # lib/shipped's path, once locate_sources has set it: in the clone, or where ours() fetches it to

die() { echo "install.sh: $*" >&2; exit 1; }   # say why the run stops, and stop it

# Piped from curl, stdin is the script; a question has to go through the
# terminal itself, when there is one.
INTERACTIVE=no
if (: </dev/tty) 2>/dev/null; then INTERACTIVE=yes; fi
ask() { # ask <prompt> → the line typed, possibly empty
  printf '%s' "$1" >/dev/tty
  IFS= read -r reply </dev/tty || reply=""
  printf '%s' "$reply"
}

# bash 3.2 (macOS) keeps the backslash in a `${x/#$HOME/\~}` replacement, so
# the ~ is spelled by hand. A HOME of /h/ names /h: under it, /h/x and the
# /h//x that "$HOME/x" builds both print ~/x.
short() { # short <path> → the path with $HOME written as ~
  local home="$HOME" rest
  while [ "${home%/}" != "$home" ]; do home="${home%/}"; done
  # Stripped to nothing, a HOME of / would hold every path; it is matched as given.
  [ -n "$home" ] || home="$HOME"
  case "$1" in
    "$home"|"$home"/*) rest="${1#"$home"}" ;;
    *) printf '%s' "$1"; return 0 ;;
  esac
  while [ "${rest#//}" != "$rest" ]; do rest="${rest#/}"; done
  [ "$rest" != / ] || rest=""
  printf '~%s' "$rest"
}
# A path that ends up inside a command line is quoted — and only such a path,
# so the usual case reads bare.
sq() { # sq <word> → the word as one shell word, quoted only when it needs it
  case "$1" in
    *[!A-Za-z0-9._/-]*) printf "'%s'" "$(printf '%s' "$1" | sed "s/'/'\\\\''/g")" ;;
    *) printf '%s' "$1" ;;
  esac
}
version_ge() { # version_ge <a> <b> → true when version a is not older than b
  [ "$(printf '%s\n%s\n' "$1" "$2" | sort -t. -k1,1n -k2,2n -k3,3n | tail -1)" = "$1" ]
}
there() { [ -e "$1" ] || [ -L "$1" ]; }   # there <path> → true when something is at <path>, a dangling symlink included
squeeze() { printf '%s' "$1" | sed 's#//*#/#g; s#\(.\)/$#\1#'; }   # squeeze <path> → it with doubled slashes and a trailing one dropped

# A Mac without the Command Line Tools still has /usr/bin/git and
# /usr/bin/python3: stubs that raise an install dialog when run. So the tool
# behind the stub is looked for, never run; `xcode-select -p` alone is not
# enough, it prints a stale selection and exits 0.
bare_shim() { # bare_shim <tool> → true when <tool> is macOS's /usr/bin stub with no developer tools behind it
  local dir
  [ "$(command -v "$1" 2>/dev/null)" = "/usr/bin/$1" ] && [ -x /usr/bin/xcode-select ] || return 1
  dir="$(/usr/bin/xcode-select -p 2>/dev/null)" && [ -x "$dir/usr/bin/$1" ] && return 1
  return 0
}

# Where a tool this setup's files run is found: on PATH, else where the shell
# piece's zshenv puts it for every zsh — ~/.local/bin first, Homebrew's two
# bin directories last — which kitty's own search covers too. A Dock-started
# kitty runs on a PATH without Homebrew's, so PATH alone undercounts.
# bin/bootstrap, which cannot source this file, searches the same directories.
TOOL_DIRS="/opt/homebrew/bin /usr/local/bin"
find_tool() { # find_tool <tool> → its path, on PATH or in ~/.local/bin or a TOOL_DIRS directory; false when none holds it
  local dir
  if dir="$(command -v "$1" 2>/dev/null)" && [ -n "$dir" ]; then printf '%s\n' "$dir"; return 0; fi
  # shellcheck disable=SC2086  # TOOL_DIRS is a list, meant to split
  for dir in "$HOME/.local/bin" $TOOL_DIRS; do
    if [ -f "$dir/$1" ] && [ -x "$dir/$1" ]; then printf '%s\n' "$dir/$1"; return 0; fi
  done
  return 1
}
tool_where() { # tool_where → where find_tool looks, for a line naming a tool it did not find: "on PATH, in ~/.local/bin, <dir> or <dir>"
  printf 'on PATH, in ~/.local/bin'
  # shellcheck disable=SC2086
  set -- $TOOL_DIRS
  while [ $# -gt 1 ]; do printf ', %s' "$1"; shift; done
  if [ $# -eq 1 ]; then printf ' or %s' "$1"; fi
}

# A directory something else manages — a dotfiles repo linked in whole — would
# receive every file written under it, so a link there stops the run.
refuse_linked_dir() { # refuse_linked_dir <dir> — stop the run when <dir> is a symlink, dangling or not; call it before the first write
  if [ -L "$1" ]; then
    die "$(short "$1") is a symlink to $(readlink "$1") — what this run writes under it would land in that directory, which something else manages. Replace the link with a directory of its own, or put the files there yourself. Nothing was changed."
  fi
}
refuse_unwritable_dir() { # refuse_unwritable_dir <dir> — stop the run when <dir> is a symlink, is there but not a writable directory, or is absent under a directory it cannot be created in; call it before the first write
  refuse_linked_dir "$1"
  if [ -e "$1" ]; then
    [ -d "$1" ] || die "$(short "$1") is not a directory. Nothing was changed."
    [ -w "$1" ] || die "$(short "$1") is not writable. Nothing was changed."
  else
    [ -w "$(dirname "$1")" ] || die "$(short "$(dirname "$1")") is not writable, so $(short "$1") cannot be created. Nothing was changed."
  fi
}
refuse_unwritable_if_there() { # refuse_unwritable_if_there <dir> — stop the run when <dir> is there but is not a directory it can write into; an absent <dir> passes; call it before the first write
  if [ -e "$1" ] && { [ ! -d "$1" ] || [ ! -w "$1" ]; }; then die "$(short "$1") is not a directory this run can write into. Nothing was changed."; fi
}
# A tool that follows XDG_CONFIG_HOME reads its files under it, while a
# piece's own paths are spelled under ~/.config. Empty, or ~/.config with a
# doubled or trailing slash, is ~/.config.
refuse_other_xdg() { # refuse_other_xdg <what follows from it> — stop the run when XDG_CONFIG_HOME names a directory other than ~/.config; call it before the first write
  if [ -n "${XDG_CONFIG_HOME:-}" ] && [ "$(squeeze "$XDG_CONFIG_HOME")" != "$(squeeze "$HOME/.config")" ]; then
    die "XDG_CONFIG_HOME is '$XDG_CONFIG_HOME', not $(squeeze "$HOME/.config"), $1. Nothing was changed."
  fi
}
# An append through a symlink lands in the file it points at, which something
# else manages, so the line belongs there. append_line_once refuses such a link
# too, but at the end of a run, with the copies already on disk; asked before
# the first write, a stopped run has changed nothing. A link whose file already
# holds the line, as this refusal advises, needs no append, so a caller asks
# only when holds_line says the line is missing.
refuse_linked_rc() { # refuse_linked_rc <file> <line> — stop the run when <file>, which the run appends <line> to, is a symlink, dangling or not; call it before the first write
  if [ -L "$1" ]; then
    die "$(short "$1") is a symlink to $(readlink "$1") — appending would write into that file, which something else manages. Add \`$2\` there instead, or replace the link. Nothing was changed."
  fi
}
# The whole setup links its files into a clone of itself, and a clone's root
# holds bin/preen and manifest.tsv. The link is read one hop, so a link that
# points at itself cannot loop, and the walk up ends at /.
links_into_clone() { # links_into_clone <path> → true when <path> is a symlink into a clone of this setup
  local target dir
  [ -L "$1" ] || return 1
  target="$(readlink "$1")"
  case "$target" in /*) ;; *) target="$(dirname "$1")/$target" ;; esac
  dir="$(cd "$(dirname "$target")" 2>/dev/null && pwd -P)" || return 1
  while :; do
    if [ -f "$dir/bin/preen" ] && [ -f "$dir/manifest.tsv" ]; then return 0; fi
    [ -n "$dir" ] || return 1
    dir="${dir%/*}"
  done
}

fetch() { # fetch <file> — one of this piece's files from SOURCE_URL into SRC, or stop
  curl -fsSL "$SOURCE_URL/$1" -o "$SRC/$1" && [ -s "$SRC/$1" ] || die "could not fetch $SOURCE_URL/$1"
}
# curl -f already refuses a 404; a caller still checks that what arrived is the
# file it asked for, because a 200 of the wrong bytes is a success.
# Only the marker file is fetched here; lib/shipped is fetched by ours(), the
# one reader, when first asked. A piece fetches its other files itself, after
# this, and knows it is on the fetched path when SRC is under WORK.
locate_sources() { # locate_sources <marker file> — set SRC and ORIGIN: beside the caller when <marker file> is there, else a fetched copy; and SHIPPED
  if [ -n "$SELF_DIR" ] && [ -f "$SELF_DIR/$1" ]; then
    SRC="$SELF_DIR"
    ORIGIN="$(short "$SRC")"
    SHIPPED="$(clone_root)/lib/shipped"
  else
    SRC="$WORK/src"
    ORIGIN="$SOURCE_URL"
    mkdir -p "$SRC"
    echo "== fetching from $SOURCE_URL =="
    fetch "$1"
    SHIPPED="$WORK/shipped"
  fi
}
clone_root() { # clone_root → the root of the clone SRC is in, PIECE's depth above it
  local root="$SRC" up="$PIECE"
  while [ -n "$up" ]; do
    root="$(dirname "$root")"
    case "$up" in */*) up="${up#*/}" ;; *) up="" ;; esac
  done
  printf '%s' "$root"
}
whole_with() { [ "$(tail -n 1 "$SRC/$1")" = "$2" ] && grep -qF -- "$3" "$SRC/$1"; }   # whole_with <file> <its last line> <text it holds> → true when $SRC/<file> ends on that line and holds that text
# A file kept outside the piece's own directory is named by its path under the
# root, and comes the way the piece's files came: from the same clone, PIECE's
# depth above them, or fetched from ROOT_URL when they were fetched.
locate_root_file() { # locate_root_file <path under the root> <its last line> <text it holds> — set SRC_ROOT to a root holding that file whole, or stop; call it after locate_sources
  local origin
  if [ "$SRC" = "$WORK/src" ]; then
    SRC_ROOT="$WORK/root"
    origin="$ROOT_URL"
    mkdir -p "$SRC_ROOT/$(dirname "$1")"
    curl -fsSL "$ROOT_URL/$1" -o "$SRC_ROOT/$1" && [ -s "$SRC_ROOT/$1" ] || die "could not fetch $ROOT_URL/$1"
  else
    SRC_ROOT="$(clone_root)"
    origin="$(short "$SRC_ROOT")"
    [ -s "$SRC_ROOT/$1" ] || die "$origin/$1 is missing or empty"
  fi
  # whole_with reads under SRC, pointed at the root for this one call.
  SRC="$SRC_ROOT" whole_with "$1" "$2" "$3" \
    || die "$origin/$1 is not this config, or did not arrive whole — it must hold \`$3\` and end on \`$2\`"
}

# What the run will touch is registered as it is decided and printed while
# nothing has moved yet; what each write did is said as it happens. A reader
# sees the blast radius before the first write, and --dry-run is the plan alone.
# Each line says what this run will do to this home, from the same decision
# the write itself acts on (the *_outcome functions below), so the plan and
# the run cannot disagree.
TOUCHING=""
touching() { # touching <path> <what it is> — register one destination for the plan
  TOUCHING="$TOUCHING$(printf '%-42s %s' "$(short "$1")" "$2")
"
}
show_plan() { # show_plan — print the registered destinations; nothing has been written yet
  [ -n "$TOUCHING" ] || return 0
  echo
  echo "== will touch =="
  printf '%s' "$TOUCHING"
}
record() { # record <line> — say what a write did
  echo "$1"
}

backup_name() { # backup_name <file> → a name beside it that nothing holds yet
  local b="$1.unpreened.$STAMP" n=1
  while [ -e "$b" ] || [ -L "$b" ]; do
    b="$1.unpreened.$STAMP.$n"
    n=$((n + 1))
  done
  printf '%s' "$b"
}
# lib/shipped lists every blob each file here has held, "<blob id> <path in
# the mirror>" a line, so a copy an earlier run made is told from your edit.
# Without the list, or anything to hash with, only the current bytes count as
# this setup's. Fetched, the list comes on the first file asked about, so a run
# with nothing in the way fetches none; a failed fetch leaves it empty — no
# list — and on disk, so a call inside `$(…)` does not fetch it again.
ours() { # ours <file> <its path in the mirror> → true when <file> is a plain file holding bytes this setup shipped at that path
  local id
  [ -n "$2" ] && [ -f "$1" ] && [ ! -L "$1" ] || return 1
  if [ "$SHIPPED" = "$WORK/shipped" ] && ! there "$SHIPPED"; then
    curl -fsSL "$ROOT_URL/lib/shipped" -o "$SHIPPED" 2>/dev/null || : > "$SHIPPED"
  fi
  [ -s "$SHIPPED" ] && id="$(blob_id "$1")" && grep -qxF -- "$id $2" "$SHIPPED"
}
# git's blob id: sha-1 over "blob <size>", a NUL, then the bytes. Asked of git
# where there is a real one, else of shasum or sha1sum, each sha-1 by default.
blob_id() { # blob_id <file> → its blob id; false with nothing to hash with
  local sum
  if command -v git >/dev/null 2>&1 && ! bare_shim git; then git hash-object --stdin < "$1"; return; fi
  sum="$(command -v shasum || command -v sha1sum)" || return 1
  { printf 'blob %d\0' "$(wc -c < "$1")"; cat "$1"; } | "$sum" | cut -d' ' -f1
}
# What a write will do, in the plan's words. The run's own line for each is
# its first word: `backed up`, then `copied`, for replaced; `left alone` for
# each kept-.
outcome_words() { # outcome_words <outcome> → the plan's words for it
  case "$1" in
    replaced) printf 'backed up, then replaced' ;;
    updated) printf 'updated (an earlier copy)' ;;
    kept-yours) printf 'left alone (yours)' ;;
    kept-setup) printf "left alone (the whole setup's link)" ;;
    kept-linked) printf 'left alone (an earlier copy, in a symlinked directory)' ;;
    kept-unwritable) printf 'left alone (an earlier copy, in a directory this run cannot write)' ;;
    *) printf '%s' "$1" ;;
  esac
}
# A file is materialised as it should land, then compared with what is there:
# identical is left untouched, so a re-run backs up nothing, and an earlier
# copy this setup shipped is replaced with no backup, holding nothing of yours.
# A symlink in the way is moved aside, link and all, even to identical
# content — the file is being replaced, and writing through the link would
# overwrite whatever it points at, a repo of yours say.
place_outcome() { # place_outcome <materialised file> <destination> [its path in the mirror] → what place will do: copied, unchanged, updated or replaced
  if ! there "$2"; then echo copied
  elif [ ! -L "$2" ] && cmp -s "$1" "$2" 2>/dev/null; then echo unchanged
  elif ours "$2" "${3:-}"; then echo updated
  else echo replaced
  fi
}
place() { # place <materialised file> <destination> [its path in the mirror] — the destination becomes this file, whatever was there backed up beside it unless this setup shipped it
  local src="$1" dst="$2" bak
  case "$(place_outcome "$src" "$dst" "${3:-}")" in
    unchanged) record "unchanged       $(short "$dst")"; return 0 ;;
    updated)
      { rm -f "$dst" && cp "$src" "$dst"; } || die "could not write $(short "$dst")"
      record "updated         $(short "$dst")"
      return 0 ;;
    replaced)
      bak="$(backup_name "$dst")"
      mv "$dst" "$bak" || die "could not move $(short "$dst") aside"
      record "backed up       $(short "$dst") -> $(short "$bak")" ;;
  esac
  cp "$src" "$dst" || die "could not write $(short "$dst")"
  record "copied          $(short "$dst")"
}
touching_place() { # touching_place <materialised file> <destination> <its path in the mirror, or ""> <what it is> — register a destination place will write, with what it will do
  touching "$2" "$4 — $(outcome_words "$(place_outcome "$1" "$2" "$3")")"
}
# Each directory made is said, so none appears that the run did not name.
make_dir() { # make_dir <dir> — create <dir> and each missing directory above it, outermost first
  if [ -d "$1" ]; then return 0; fi
  make_dir "$(dirname "$1")"
  mkdir "$1" || die "could not create $(short "$1")"
  record "created         $(short "$1")"
}
copy_into() { # copy_into <file> <destination> [its path in the mirror] — place it, creating each directory missing above it
  make_dir "$(dirname "$2")"
  place "$1" "$2" "${3:-}"
}
# For a file the tool reads by a fixed name of its own: a drop-in cannot layer
# under such a name, so whatever is there stays, backup or no backup — but an
# earlier copy this setup shipped, updated where the run could have copied it:
# its directory not a symlink, and writable. The run says whether its bytes
# are this file's, never whose the file is; a symlink, as in place(), is never
# `unchanged`. The plan says more, because a reader decides on it: whatever
# is not this setup's bytes is yours — a symlink too — unless it links into a
# clone of the whole setup.
if_absent_outcome() { # if_absent_outcome <file> <destination> [its path in the mirror] → what copy_if_absent will do: copied, unchanged, updated, or kept-yours, kept-setup, kept-linked or kept-unwritable, each left alone
  if ! there "$2"; then echo copied
  elif [ ! -L "$2" ] && cmp -s "$1" "$2" 2>/dev/null; then echo unchanged
  elif ours "$2" "${3:-}"; then
    if [ -L "$(dirname "$2")" ]; then echo kept-linked
    elif [ -w "$(dirname "$2")" ]; then echo updated
    else echo kept-unwritable
    fi
  elif links_into_clone "$2"; then echo kept-setup
  else echo kept-yours
  fi
}
copy_if_absent() { # copy_if_absent <file> <destination> [its path in the mirror] — copy only when nothing is at the destination, or an earlier copy this setup shipped; anything else there stays
  case "$(if_absent_outcome "$1" "$2" "${3:-}")" in
    copied)
      cp "$1" "$2" || die "could not write $(short "$2")"
      record "copied          $(short "$2")" ;;
    unchanged) record "unchanged       $(short "$2")" ;;
    updated) place "$1" "$2" "${3:-}" ;;
    *) record "left alone      $(short "$2")" ;;
  esac
}
touching_if_absent() { # touching_if_absent <file> <destination> <its path in the mirror, or ""> <what it is> — register a destination copy_if_absent will consider, with what it will do
  touching "$2" "$4 — $(outcome_words "$(if_absent_outcome "$1" "$2" "$3")")"
}
# Such a file in a directory of its own, ~/.config/<tool>/: the directory is
# made, and held to the symlink policy, only when the file is absent and so
# copied. A file already there is never a refusal, whatever holds it.
touching_dir_for() { # touching_dir_for <file> <what its directory is> — register <file>'s directory for the plan when copy_if_absent_into will create it
  if ! there "$1" && [ ! -d "$(dirname "$1")" ]; then touching "$(dirname "$1")" "$2"; fi
}
refuse_dir_for() { # refuse_dir_for <file> — when nothing is at <file>, stop the run over its directory if that is a symlink or not one it can write into; call it before the first write
  there "$1" && return 0
  refuse_linked_dir "$(dirname "$1")"
  refuse_unwritable_if_there "$(dirname "$1")"
}
copy_if_absent_into() { # copy_if_absent_into <file> <destination> [its path in the mirror] — copy_if_absent, first creating the destination's directory when nothing is at it
  there "$2" || make_dir "$(dirname "$2")"
  copy_if_absent "$1" "$2" "${3:-}"
}
holds_line() { # holds_line <file> <line> → true when <file>, followed if a symlink, is a regular file holding that exact whole line
  [ -f "$1" ] && grep -qxF -- "$2" "$1" 2>/dev/null
}
line_outcome() { # line_outcome <file> <line> → what append_line_once will do: already there, appended or created
  if holds_line "$1" "$2"; then echo "already there"
  elif there "$1"; then echo appended
  else echo created
  fi
}
# A symlink is refused rather than followed: the target is a file something else
# manages, and an append through the link lands in it. One whose file already
# holds the line needs no append.
append_line_once() { # append_line_once <file> <line> — the file ends up holding that exact line, once
  local file="$1" line="$2"
  case "$(line_outcome "$file" "$line")" in
    "already there") record "already there   $(short "$file")" ;;
    appended)
      if [ -L "$file" ]; then die "$(short "$file") is a symlink to $(readlink "$file") — whatever manages that file should carry this line, not this installer"; fi
      # A last line with no newline of its own would otherwise take this one onto its end.
      [ -z "$(tail -c 1 "$file")" ] || printf '\n' >> "$file"
      printf '%s\n' "$line" >> "$file"
      record "appended        $(short "$file")" ;;
    created)
      printf '%s\n' "$line" > "$file"
      record "created         $(short "$file")" ;;
  esac
}
touching_line() { # touching_line <file> <line> — register <file> for the plan as append_line_once will leave it: already there, one line appended, or created
  case "$(line_outcome "$1" "$2")" in
    "already there") touching "$1" "already there: $2" ;;
    appended) touching "$1" "one line appended: $2" ;;
    created) touching "$1" "created: $2" ;;
  esac
}
