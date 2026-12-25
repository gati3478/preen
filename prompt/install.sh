#!/usr/bin/env bash
{ # The run is one command: bash reads to its closing brace, the script's
# last line, before it runs any of it, so a download cut anywhere past this
# line fails and runs nothing. Read from a pipe a line at a time, a script cut
# before its last write left the run half done, and exit 0.
usage() { cat <<'EOF'
usage: ./prompt/install.sh [--with-starship | --no-starship]
                           [--account-label NAME | --no-account] [--dry-run]

Take this statusline alone.

Copies cship.toml — and starship.toml if you say so — into ~/.config, wires
cship into ~/.claude/settings.json, and prints what it did and what it left
alone. Copies, never symlinks, and nothing here points back at this repo
afterwards.

  from a clone:    ./prompt/install.sh [flags]
  from the mirror: curl -fsSL https://raw.githubusercontent.com/gati3478/preen/v3.7.0/prompt/install.sh | bash -s -- [flags]

It asks two questions when it has a terminal to ask on and a cship it can
use. The first two flag pairs below answer one each; with both answered it
asks nothing, and with no terminal it takes the defaults — starship.toml
left alone, the account module hidden.

To update, run the install line from this piece's page again, which names
the newest release: an earlier copy this setup shipped is replaced
with no backup, and anything else is overwritten only after a timestamped
backup beside it. A statusLine entry that runs anything but cship is left
alone. A re-run with nothing changed rewrites nothing. Every refusal comes
before the first write; a
symlinked ~/.config is one. Only a write the system then fails, to a file
flagged immutable say, stops a run part way. A symlinked ~/.claude or
settings.json is written through, as Claude Code writes through it, and the
plan names where. After the whole setup, whose configs are links into its
clone, this leaves those links as they are, so the account module can be
labelled but not hidden, and wires settings.json, which the setup does not.
Refuses to run as root.

  --with-starship | --no-starship       take starship.toml too — this REPLACES
                                        your shell prompt, not only line 1
  --account-label NAME | --no-account   what line 2 calls your account, or
                                        hide the module in your copy
  --dry-run                             print what the run would touch and
                                        stop, having written nothing — cship
                                        need not be installed yet
  -h, --help                            print this and exit

  PREEN_SOURCE   piped, a preen tree to fetch from instead of this release,
                 as a URL or file://
  PROMPT_SOURCE  piped, this piece's directory in such a tree; the rest
                 comes from the tree it is in, unless PREEN_SOURCE names one
EOF
}
set -euo pipefail

# Every argument is answered before the temp directory and the helper's fetch,
# so --help and an argument error write nothing and need no network. The
# helper's die is not loaded yet, and exits 1 where an argument error is 2.
for arg in "$@"; do case "$arg" in -h|--help) usage; exit 0 ;; esac; done
bad_arg() { echo "install.sh: $* (see --help)" >&2; exit 2; }
# The label lands inside a JSON string inside a shell command line. Letters,
# digits, space, dot, underscore, dash — at least one not a space — and
# nothing else: byte-wise, so a newline or a non-ASCII letter is refused too.
label_ok() {
  [ -n "${1// /}" ] && [ "$(printf '%s' "$1" | LC_ALL=C tr -d 'A-Za-z0-9._ -' | wc -c)" -eq 0 ]
}
with_starship=""
account_mode=""
account_label=""
dry_run=no
while [ $# -gt 0 ]; do
  case "$1" in
    --with-starship) with_starship=yes ;;
    --no-starship)   with_starship=no ;;
    --no-account)    account_mode=hide ;;
    --dry-run)       dry_run=yes ;;
    --account-label)
      # `-*`, not `--*`: the guard catches a forgotten name followed by a
      # flag, short or long, so `--account-label -x` does not take `-x` as the
      # label. A label that genuinely starts with a dash is the price.
      case "${2:-}" in ''|-*) bad_arg "--account-label needs a name after it, or say --no-account" ;; esac
      shift
      label_ok "$1" || bad_arg "--account-label: a name of letters, digits, space, '.', '_', '-', or say --no-account"
      account_label="$1"
      account_mode=label
      ;;
    *) bad_arg "unknown argument: $1" ;;
  esac
  shift
done

# ── the shared helper ────────────────────────────────────────────────────────
# The generic half of every drop-in installer here: the questions, the source
# resolution, the copies and their backup rule. Beside this script in a clone;
# otherwise fetched from the mirror exactly as the configs are — same trust,
# same mechanism — and checked for its marker line before it is sourced.
PIECE="prompt"   # this piece's path under the mirror root
PREEN_REF=v3.7.0   # this installer's release: the tag it fetches from, and the helper's marker
# A slash ending an override would double the one joined after it, and leave
# a root taken from it a level too deep.
trim_slash() { printf '%s' "$1" | sed 's#/*$##'; }   # trim_slash <url> → it with any trailing slash dropped
ROOT_URL="$(trim_slash "${PREEN_SOURCE:-https://raw.githubusercontent.com/gati3478/preen/$PREEN_REF}")"
SOURCE_URL="$(trim_slash "${PROMPT_SOURCE:-$ROOT_URL/$PIECE}")"
# PROMPT_SOURCE names this piece's directory and the helper sits a level above
# it, so an override takes the root with it instead of leaving it on the mirror.
if [ -n "${PROMPT_SOURCE:-}" ] && [ -z "${PREEN_SOURCE:-}" ]; then ROOT_URL="${SOURCE_URL%/*}"; fi

SELF_DIR=""
if [ -n "${BASH_SOURCE[0]:-}" ]; then SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)" || SELF_DIR=""; fi
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

# The shared library comes from this script's own tree, else from the root
# the configs come from, never the shell's directory. Its marker names its
# release; another release's may not do what this installer asks.
helper_ok() { # helper_ok <file> <where it is from> → true when it is this release's helper, false when it is no helper; stops the run on another release's
  grep -qxF "PREEN_INSTALL_LIB=$PREEN_REF" "$1" && return 0
  grep -q '^PREEN_INSTALL_LIB=' "$1" || return 1
  echo "install.sh: $2 is preen $(sed -n 's/^PREEN_INSTALL_LIB=//p' "$1") but this installer is $PREEN_REF" >&2
  exit 1
}
LIB=""
candidate="$SELF_DIR/../lib/install.sh"
if [ -f "$candidate" ] && helper_ok "$candidate" "$candidate"; then LIB="$candidate"; fi
if [ -z "$LIB" ]; then
  LIB="$WORK/lib.sh"
  curl -fsSL "$ROOT_URL/lib/install.sh" -o "$LIB" 2>/dev/null || { echo "install.sh: could not fetch $ROOT_URL/lib/install.sh" >&2; exit 1; }
  helper_ok "$LIB" "$ROOT_URL/lib/install.sh" || { echo "install.sh: $ROOT_URL/lib/install.sh is not the shared installer helper" >&2; exit 1; }
  # A download cut off past the marker line passes the check above and then
  # fails to parse — and a parse failure inside `source` is masked to exit 0 by
  # the EXIT trap, so `curl … | bash && echo installed` would print installed.
  bash -n "$LIB" 2>/dev/null || { echo "install.sh: $ROOT_URL/lib/install.sh did not arrive whole — try again" >&2; exit 1; }
fi
# shellcheck source=../lib/install.sh
. "$LIB"

CSHIP_FLOOR="2.1.0"   # the token count's {used} and the compaction counter arrived here; an older cship prints "{used}k"
REFRESH_SECONDS=60    # re-render on a timer, so the clock and windows move while idle
CONFIG_DIR="$HOME/.config"
CLAUDE_DIR="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"   # Claude Code's own override for where settings.json lives
SETTINGS="$CLAUDE_DIR/settings.json"

[ "$(id -u)" -eq 0 ] && die "refusing to run as root — this installs user files"

# ── where the configs come from ──────────────────────────────────────────────
locate_sources cship.toml
# curl -f already refuses a 404; this refuses a 200 that is not the file, and
# an empty or foreign file beside a clone.
{ [ -s "$SRC/cship.toml" ] && grep -q '^\[cship\]' "$SRC/cship.toml"; } || die "$ORIGIN/cship.toml is not a cship config"

# ── dependencies ─────────────────────────────────────────────────────────────
echo "== dependencies =="
cship_bin="$(command -v cship 2>/dev/null || true)"
# cship's installer puts it in ~/.local/bin, cargo in ~/.cargo/bin; neither
# need be on PATH for the statusline, which is wired by absolute path below.
for candidate in "$HOME/.local/bin/cship" "$HOME/.cargo/bin/cship"; do
  if [ -z "$cship_bin" ] && [ -x "$candidate" ]; then cship_bin="$candidate"; fi
done
cship_routes="  curl -fsSL https://cship.dev/install.sh | bash     # binary + a starter config + statusLine wiring
  cargo install cship                                 # binary only"
# Past this check nothing up to the plan runs cship or needs its path, so a
# dry run whose real run would stop here still prints the plan.
cship_stops=no
if [ -z "$cship_bin" ]; then
  [ "$dry_run" = yes ] || die "cship not found. Install it first, either way, then re-run this:
$cship_routes"
  cship_stops=yes
  echo "cship not found — a real run stops here, before any write. Install it first, either way:"
  echo "$cship_routes"
else
  case "$cship_bin" in /*) ;; *) cship_bin="$(cd "$(dirname "$cship_bin")" && pwd)/${cship_bin##*/}" ;; esac   # a relative PATH entry
  cship_version="$("$cship_bin" --version 2>/dev/null | awk '{ print $2 }' || true)"   # a failing --version must not end the run
  # cship 2.2.0 prints a bare `2.2.0`. If upstream ever tags with a `v`, the
  # comparison below would sort `v2.3.0` under `2.1.0` and refuse every
  # install — telling an adopter their NEWER cship is too old.
  cship_version="${cship_version#v}"
  if [ -z "$cship_version" ] || ! version_ge "$cship_version" "$CSHIP_FLOOR"; then
    [ "$dry_run" = yes ] || die "cship ${cship_version:-with no version} at $cship_bin — this config needs $CSHIP_FLOOR or newer"
    cship_stops=yes
    echo "cship ${cship_version:-with no version} at $(short "$cship_bin") — this config needs $CSHIP_FLOOR or newer, so a real run stops here, before any write. Upgrade it, either way:"
    echo "$cship_routes"
  else
    echo "cship $cship_version at $(short "$cship_bin")"
  fi
fi

# starship 1.26 creates ~/.cache/starship on any invocation, --version
# included, so its cache goes to this run's temp directory, gone on exit: a
# dry run leaves the home alone.
export STARSHIP_CACHE="$WORK/starship-cache"
starship_bin="$(command -v starship 2>/dev/null || true)"
if [ -n "$starship_bin" ]; then
  echo "starship $("$starship_bin" --version 2>/dev/null | head -1 | awk '{ print $2 }') at $(short "$starship_bin")"
else
  echo "starship not on PATH — line 1 of the statusline stays absent until it is; lines 2 and 3 render regardless"
fi

# ── settings.json, probed before anything is written ─────────────────────────
# Apple's python3 caches the bytecode of every module it imports under
# ~/Library/Caches/com.apple.python, and a dry run must leave the home
# untouched. Off, for every python this script runs.
export PYTHONDONTWRITEBYTECODE=1
# bare_shim sees the Command Line Tools stub without running it. A python3
# that passes is still run once: one with developer tools behind it fails too
# while their licence is unaccepted.
python3_bin="$(command -v python3 2>/dev/null || true)"
no_python="no working python3"
if [ -n "$python3_bin" ] && bare_shim python3; then
  python3_bin=""
  no_python="python3 needs the Command Line Tools here (xcode-select --install)"
fi
if [ -n "$python3_bin" ] && ! "$python3_bin" -c 'import json' >/dev/null 2>&1; then python3_bin=""; fi
if [ -z "$python3_bin" ]; then echo "$no_python — the statusLine entry will be printed for you to add, not written"; fi
if [ -e "$CLAUDE_DIR" ] && [ ! -d "$CLAUDE_DIR" ]; then die "$(short "$CLAUDE_DIR") is not a directory. Nothing was changed."; fi
if [ -L "$SETTINGS" ] && [ ! -e "$SETTINGS" ]; then die "$(short "$SETTINGS") is a symlink to nothing — fix it, then re-run. Nothing was changed."; fi
if [ -d "$SETTINGS" ]; then die "$(short "$SETTINGS") is a directory. Nothing was changed."; fi
# A linked ~/.claude or settings.json is followed, as Claude Code follows it
# (see wire below), and the plan names where the write lands.
one_hop() { # one_hop <link> → where it points, as an absolute path resolved against the link's real directory
  local t
  t="$(readlink "$1")"
  case "$t" in /*) ;; *) t="$(cd "$(dirname "$1")" && pwd -P)/$t" ;; esac
  printf '%s' "$t"
}
settings_through=""
if [ -L "$SETTINGS" ]; then
  settings_through=" — written through a symlink to $(short "$(one_hop "$SETTINGS")")"
elif [ -L "$CLAUDE_DIR" ]; then
  settings_through=" — written through a symlink to $(short "$(one_hop "$CLAUDE_DIR")/settings.json")"
fi
# States: nodir (no Claude Code yet) · nopython · absent (no file, or no
# statusLine in it) · cship (any entry that runs cship — its installer's bare
# `cship`, or a lone cship path with at most a CSHIP_ACCOUNT prefix, this
# script's own included — which is taken over) · other (anything else runs
# there: left alone).
existing_command=""
existing_refresh=""
if [ ! -d "$CLAUDE_DIR" ]; then
  settings_state=nodir
elif [ -z "$python3_bin" ]; then
  settings_state=nopython
elif [ ! -f "$SETTINGS" ]; then
  settings_state=absent
else
  probe="$("$python3_bin" - "$SETTINGS" <<'PY'
import json, os, shlex, sys
def out(state, command="", refresh="none"):
    print(state); print(command); print(refresh); sys.exit(0)
try:
    with open(sys.argv[1], encoding="utf-8") as fh:
        data = json.load(fh)
except (OSError, ValueError):
    data = None
if not isinstance(data, dict):
    out("invalid")
entry = data.get("statusLine")
if entry is None:
    out("absent")
if not isinstance(entry, dict):
    out("other", json.dumps(entry))
cmd = entry.get("command")
try:
    words = shlex.split(cmd) if isinstance(cmd, str) else []
except ValueError:
    words = []
ours = (entry.get("type") == "command" and len(words) in (1, 2)
        and (len(words) == 1 or words[0].startswith("CSHIP_ACCOUNT="))
        and os.path.basename(words[-1]) == "cship")
out("cship" if ours else "other", cmd if isinstance(cmd, str) else json.dumps(entry), entry.get("refreshInterval", "none"))
PY
)"
  settings_state="${probe%%$'\n'*}"; probe="${probe#*$'\n'}"
  existing_command="${probe%%$'\n'*}"; existing_refresh="${probe#*$'\n'}"
  [ "$settings_state" = invalid ] && die "$(short "$SETTINGS") is not a JSON object — fix it, then re-run. Nothing was changed."
fi
case "$settings_state" in absent|cship)   # the rewrite and its backup both need room
  if [ ! -w "$CLAUDE_DIR" ] || { [ -e "$SETTINGS" ] && [ ! -w "$SETTINGS" ]; }; then
    die "$(short "$SETTINGS") or $(short "$CLAUDE_DIR") is not writable. Nothing was changed."
  fi
  ;;
esac

# ── ~/.config, refused before a question is asked ────────────────────────────
refuse_unwritable_dir "$CONFIG_DIR"

# After the whole setup these are links into its clone: replacing one would
# turn preen doctor red, and settings.json, which the setup never wires, is
# what is left to do. Known before the questions, so they offer only what the
# run will do.
cship_linked=no
starship_linked=no
if links_into_clone "$CONFIG_DIR/cship.toml"; then cship_linked=yes; fi
if links_into_clone "$CONFIG_DIR/starship.toml"; then starship_linked=yes; fi

# ── the two questions ────────────────────────────────────────────────────────
# A dry run whose real run would stop at cship asks neither: the answers
# shape a run that stops before its first write. The plan says what each
# would add instead.
starship_unasked=no
account_unasked=no
if [ -z "$with_starship" ]; then
  with_starship=no
  if [ "$INTERACTIVE" = yes ] && [ "$starship_linked" = no ] && [ "$cship_stops" = yes ]; then
    starship_unasked=yes
  elif [ "$INTERACTIVE" = yes ] && [ "$starship_linked" = no ]; then
    echo
    echo "== starship =="
    echo "starship.toml here styles line 1 — and, because starship reads one file, your shell prompt."
    echo "Taking it replaces $(short "$CONFIG_DIR/starship.toml") (backed up first)."
    case "$(ask 'Take starship.toml too? [y/N] ')" in [yY]*) with_starship=yes ;; esac
  fi
fi
if [ -z "$account_mode" ]; then
  # Hiding is a line in cship.toml, and the setup's is not this run's to edit.
  account_mode=hide
  blank="Blank hides the module in your copy."
  blank_prompt="hide"
  blank_instead="hiding the module instead"
  if [ "$cship_linked" = yes ]; then
    account_mode=leave
    blank="Blank leaves the module as the setup's $(short "$CONFIG_DIR/cship.toml") has it."
    blank_prompt="leave it as it is"
    blank_instead="leaving the module as it is"
  fi
  if [ "$INTERACTIVE" = yes ] && [ "$cship_stops" = yes ]; then
    account_unasked=yes
  elif [ "$INTERACTIVE" = yes ]; then
    echo
    echo "== account label =="
    echo "Line 2 names the account a session runs under. Left to itself the module shows the"
    echo "organisation name cship fetches, and on a personal account that is your email address."
    echo "A label here is shown instead, fetched from nowhere."
    echo "$blank"
    reply="$(ask "Label (blank = $blank_prompt): ")"
    if label_ok "$reply"; then
      account_mode=label
      account_label="$reply"
    elif [ -n "$reply" ]; then
      echo "letters, digits, space, '.', '_', '-' only — $blank_instead"
    fi
  fi
fi

# ── the last refusals, before the first write ────────────────────────────────
wanted="cship.toml"
if [ "$with_starship" = yes ]; then wanted="cship.toml starship.toml"; fi
for f in $wanted; do
  if [ -d "$CONFIG_DIR/$f" ] && [ ! -L "$CONFIG_DIR/$f" ]; then die "$(short "$CONFIG_DIR/$f") is a directory. Nothing was changed."; fi
done
# Fetched for the plan too when the question is skipped, so the plan can say
# what taking it would do.
if { [ "$with_starship" = yes ] || [ "$starship_unasked" = yes ]; } && [ "$starship_linked" = no ] && [ "$SRC" = "$WORK/src" ]; then fetch starship.toml; fi

# ── the copies ───────────────────────────────────────────────────────────────
# The copy is the source byte for byte, or with the account hidden: cship's
# own switch under [cship.account], and the module's slot dropped — the space
# that separated it from $cship.model would otherwise stay as a blank cell on
# line 2. Either way the header and the slot must each appear once, so a file
# that is not this config is refused rather than copied. awk passes every
# other byte through, Nerd Font glyphs included.
prepare_copy() { # prepare_copy <source> <copy> hide|keep
  awk -v mode="$3" '
    /^\[cship\.account\][[:space:]]*(#.*)?$/ { header++; print; if (mode == "hide") print "disabled = true"; next }
    { slot += gsub(/\$cship\.account /, (mode == "hide") ? "" : "&"); print }
    END { if (header != 1 || slot != 1) exit 1 }
  ' "$1" > "$2" || die "$ORIGIN/cship.toml is not the shape this installer knows — [cship.account] and its slot in lines must each appear once"
}
if [ "$cship_linked" = no ]; then
  if [ "$account_mode" = hide ]; then prepare_copy "$SRC/cship.toml" "$WORK/cship.toml" hide; else prepare_copy "$SRC/cship.toml" "$WORK/cship.toml" keep; fi
fi

# ── settings.json: what the wiring will do ───────────────────────────────────
command="$(sq "$cship_bin")"
if [ "$account_mode" = label ]; then
  # The same path cship gives a multi-account launcher: the process that
  # starts cship states the account, and cship fetches nothing for it.
  command="CSHIP_ACCOUNT='{\"organization_name\":\"$account_label\"}' $command"
fi
manual_entry="\"statusLine\": { \"type\": \"command\", \"command\": \"${command//\"/\\\"}\", \"refreshInterval\": $REFRESH_SECONDS }"
settings_outcome() { # settings_outcome → what the wiring will do: created, added or replaced (each written), unchanged, or other, nopython or nodir (each left as it is, the entry printed to add by hand)
  case "$settings_state" in
    absent) if [ -f "$SETTINGS" ]; then echo added; else echo created; fi ;;
    cship)
      if [ "$existing_command" = "$command" ] && [ "$existing_refresh" = "$REFRESH_SECONDS" ]; then echo unchanged; else echo replaced; fi ;;
    *) echo "$settings_state" ;;
  esac
}

# ── what this run will touch, said before the first write ────────────────────
[ -d "$CONFIG_DIR" ] || touching "$CONFIG_DIR" "the directory configs live under, created"
if [ "$cship_linked" = yes ]; then
  echo "$(short "$CONFIG_DIR/cship.toml") is linked by the setup — left as it is"
else
  touching_place "$WORK/cship.toml" "$CONFIG_DIR/cship.toml" "$PIECE/cship.toml" "the statusline's config"
fi
if [ "$starship_linked" = yes ]; then
  echo "$(short "$CONFIG_DIR/starship.toml") is linked by the setup — left as it is"
elif [ "$with_starship" = yes ]; then
  touching_place "$SRC/starship.toml" "$CONFIG_DIR/starship.toml" "$PIECE/starship.toml" "line 1, and your shell prompt with it"
elif [ "$starship_unasked" = yes ]; then
  touching "$CONFIG_DIR/starship.toml" "line 1, and your shell prompt with it — $(outcome_words "$(place_outcome "$SRC/starship.toml" "$CONFIG_DIR/starship.toml" "$PIECE/starship.toml")"), if you take it when asked"
fi
case "$(settings_outcome)" in
  created)   touching "$SETTINGS" "the statusLine entry — created, holding it$settings_through" ;;
  added)     touching "$SETTINGS" "the statusLine entry — backed up, then added$settings_through" ;;
  replaced)  touching "$SETTINGS" "the statusLine entry — backed up, then replaced: it runs cship already$settings_through" ;;
  unchanged) touching "$SETTINGS" "the statusLine entry — unchanged: it runs this already" ;;
  other)     touching "$SETTINGS" "the statusLine entry — left alone (it runs something else); the entry is printed to set by hand" ;;
  nopython)  touching "$SETTINGS" "the statusLine entry — not written ($no_python); the entry is printed to add by hand" ;;
  nodir)     touching "$SETTINGS" "the statusLine entry — not written (no $(short "$CLAUDE_DIR")); the entry is printed to add once Claude Code is installed" ;;
esac
show_plan
if [ "$dry_run" = yes ]; then
  echo
  case "$starship_unasked:$account_unasked" in
    yes:yes) echo "With cship $CSHIP_FLOOR or newer, a real run asks first whether to take starship.toml, and what line 2 calls your account; the plan above is for a blank answer to the second." ;;
    yes:no)  echo "With cship $CSHIP_FLOOR or newer, a real run asks first whether to take starship.toml." ;;
    no:yes)  echo "With cship $CSHIP_FLOOR or newer, a real run asks first what line 2 calls your account; the plan above is for a blank answer." ;;
  esac
  echo "Nothing was written. Drop --dry-run to do it."
  exit 0
fi

echo
echo "== copying =="
if [ "$cship_linked" = yes ] && [ "$starship_linked" = yes ]; then
  echo "nothing to copy — cship.toml and starship.toml are the setup's links into its clone, left as they are"
fi
if [ "$cship_linked" = no ]; then
  copy_into "$WORK/cship.toml" "$CONFIG_DIR/cship.toml" "$PIECE/cship.toml"
fi
if [ "$starship_linked" = no ]; then
  if [ "$with_starship" = yes ]; then
    place "$SRC/starship.toml" "$CONFIG_DIR/starship.toml" "$PIECE/starship.toml"
  else
    echo "left alone      $(short "$CONFIG_DIR/starship.toml")   (say --with-starship to take it)"
  fi
fi

# ── settings.json ────────────────────────────────────────────────────────────
echo
echo "== wiring =="
# settings.json is not placed the way the configs are: it is one key merged into
# a file Claude Code itself writes through a symlink — one hop, a temp file
# renamed onto the link's target (2.1.280) — so a symlink here is written
# through as well, and its backup is a copy beside the link.
wire() { # back up the file if there is one, set statusLine, keep every other key
  local bak
  if [ -f "$SETTINGS" ]; then
    bak="$(backup_name "$SETTINGS")"
    cp "$SETTINGS" "$bak"
    echo "backed up       $(short "$SETTINGS") -> $(short "$bak")"
  fi
  "$python3_bin" - "$SETTINGS" "$command" "$REFRESH_SECONDS" <<'PY'
import json, sys
path, command, refresh = sys.argv[1], sys.argv[2], int(sys.argv[3])
try:
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
except FileNotFoundError:
    data = {}
entry = data.get("statusLine")
entry = dict(entry) if isinstance(entry, dict) else {}   # a padding you set on it stays
entry.update({"type": "command", "command": command, "refreshInterval": refresh})
data["statusLine"] = entry
with open(path, "w", encoding="utf-8") as fh:
    json.dump(data, fh, indent=2, ensure_ascii=False)
    fh.write("\n")
PY
  echo "wired           $(short "$SETTINGS")$settings_through"
  wired="wired — statusLine runs $(short "$cship_bin") every $REFRESH_SECONDS s"
  label_applied=yes
}
wired="not wired"
label_applied=no
case "$(settings_outcome)" in
  created|added) wire ;;
  unchanged)
    echo "unchanged       $(short "$SETTINGS") — statusLine already runs this"
    wired="unchanged — statusLine already runs this"
    label_applied=yes
    ;;
  replaced)
    # cship's own installer writes `"command": "cship"` and nothing else;
    # this config wants the same binary with a refresh timer and, if you
    # gave one, the label. Same tool, so it is taken over — and said.
    echo "statusLine in $(short "$SETTINGS") runs cship already ($existing_command) — replacing it with this config's entry"
    wire
    ;;
  other)
    wired="left alone — statusLine runs something else"
    echo "statusLine in $(short "$SETTINGS") runs something other than a bare cship — left as it is:"
    echo "  $existing_command"
    echo "To switch to this config, set it by hand to:"
    echo "  $manual_entry"
    ;;
  nopython)
    wired="not wired — $no_python"
    echo "$no_python, so $(short "$SETTINGS") was not edited. Add this by hand:"
    echo "  $manual_entry"
    ;;
  nodir)
    wired="not wired — no $(short "$CLAUDE_DIR")"
    echo "$(short "$CLAUDE_DIR") does not exist — is Claude Code installed? Once it is, add to $(short "$SETTINGS"):"
    echo "  $manual_entry"
    ;;
esac

# ── what happened ────────────────────────────────────────────────────────────
echo
echo "== summary =="
if [ "$cship_linked" = yes ]; then
  echo "cship.toml      $(short "$CONFIG_DIR/cship.toml") — linked by the setup, left as it is"
else
  echo "cship.toml      $(short "$CONFIG_DIR/cship.toml")"
fi
case "$with_starship:$starship_linked:${STARSHIP_CONFIG:-}" in
  *:yes:*)   echo "starship.toml   $(short "$CONFIG_DIR/starship.toml") — linked by the setup, left as it is" ;;
  yes:no:)   echo "starship.toml   $(short "$CONFIG_DIR/starship.toml") — your shell prompt too, from the next shell" ;;
  yes:no:*)  echo "starship.toml   $(short "$CONFIG_DIR/starship.toml") — but \$STARSHIP_CONFIG is set, and starship reads that for your prompt and for line 1, so the copy serves nothing until it is unset" ;;
  *)         echo "starship.toml   left alone" ;;
esac
# Hiding the module is a line in cship.toml, and the setup's is not this run's
# to edit; the label rides the statusLine command instead.
case "$account_mode:$label_applied:$cship_linked" in
  hide:*:yes)  echo "account         NOT hidden — $(short "$CONFIG_DIR/cship.toml") is the setup's, not a copy of yours; --account-label NAME labels it instead" ;;
  leave:*)     echo "account         left as the setup's $(short "$CONFIG_DIR/cship.toml") has it — --account-label NAME labels it instead" ;;
  hide:*)      echo "account         hidden in your copy — disabled = true under [cship.account], its slot dropped from line 2" ;;
  label:yes:*) echo "account         \"$account_label\", via CSHIP_ACCOUNT in the statusLine command" ;;
  label:no:*)  echo "account         \"$account_label\" NOT applied — it rides the statusLine command, which was not written (see above)" ;;
esac
echo "settings.json   $wired"
echo
echo "Next: start claude. The statusline appears after the first response. Icons need a Nerd Font in the terminal."
}
