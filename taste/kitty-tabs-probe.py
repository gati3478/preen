# What the tab bar drawer draws, as JSON, for pref-check's `kittytabs` reader:
# argv's last two words are this file and the drawer, and the kitty.conf
# beside the drawer supplies the colours, the bell's symbol and the tabs'
# font styles. Run only as `kitty +runpy 'import sys;
# exec(open(sys.argv[-2]).read(), globals())' <this file> <drawer>`, which
# execs Python in-process and opens no window. No kitty is running here, so
# the drawer's lookups of live tabs are answered by the fixture in TABS, and a vertical bar is laid out as kitty 0.51.1's
# TabBar.update_vertical lays it out: every tab measured, then drawn on rows
# kitty first fills with the tab's colours, a blank row between tabs while all
# of them fit with one, and an ellipsis in the last row when they do not. A
# horizontal bar is laid out as its TabBar.update_horizontal does for a custom
# drawer: every tab measured at any length, an even share of the columns for
# each tab that wants more, a column held back for each of those, and what is
# left handed to the active tab first.
#
# The fixture's directories: `alpha`, which the shell reported while a helper
# runs elsewhere; `delta`, which no shell reported; `theta`, behind ssh, which
# is its oldest process's, the ssh a helper in the foreground group and not
# its leader, named `ssh` in one tab and by a path in another case in the
# other; `beta`; home; and none at all. In bar order: alpha three times, a
# group; delta alone; theta twice; alpha alone, a stray; beta twice; home
# alone; alpha twice, a later group; and the tab with no directory. Each tab's title, account, bell and program status are beside it
# in TABS, the statuses as kitty 0.51.1's status_symbol writes them. Hue pins
# are stubbed out, so a directory's hue is its checksum's on every machine.
#
# The bars, by key, 28 columns unless named:
#   tall, snug, grouped, tight, lines  tab_title_max_lines above the bar's
#                 rows, so the drawer owns every row, at 37, 33, 26, 20 and 15
#                 rows
#   packed        grouped, of the first five tabs in 9 rows: the last two are
#                 tabs alone, side by side
#   tall_inner    tall with tab 9 active, which does not start its group; tab 1
#                 is active wherever this list or a fixture names no other
#   tall_last     tall with tab 13 active, the last, in no group
#   plus          tall with the `+` tab kitty adds after the last
#   narrow        tall, 12 columns wide
#   low           tab_title_max_lines 1, kitty's default, below the bar's 37
#                 rows
#   exact         tall with tab_title_max_lines the bar's rows exactly
#   full          a row a tab and none over: thirteen rows
#   overflow      thirteen tabs in 9 rows: kitty draws those that fit and an
#                 ellipsis
#   right         tall, at the window's right edge
#   filtered      of the tabs in FILTERED_TABS, one of them hidden by the
#                 bar's filter
#   edge          of the tabs in EDGE_TABS, the sixth active, 20 rows
#   edge_snug     the same in 17, the snug form
#   dragged       plus, its tab kitty's for a window dragged by its title bar
#   plus_exact    plus in the tall form's fewest rows, which kitty's own tab
#                 makes one too few
#   pinned        tall, with alpha's hue pinned as a tab_hues.json pins it
#   pinned_slashed  of SLASHED_TABS, 7 rows, with zeta's hue pinned
#   marks         of the tabs in MARKS_TABS, whose statuses carry a count or
#                 no percentage, 9 rows
#   marks_edge    marks, as narrow as leaves the second tab's percentage its
#                 room exactly
#   sliver        tall, 6 columns wide
#   slim          tall, 9 columns wide
#   sole          tall, of the first tab alone: the bar tab_bar_min_tabs 1
#                 keeps on screen
#   dealt         of the tabs in DEALT_TABS, 26 rows
#   hued_out      of HUED_OUT_TABS, 22 rows
#   joined        of JOINED_TABS, 30 rows
#   widened, strip_widened  of WIDENED_TABS, 20 rows, and of
#                 STRIP_WIDENED_TABS, 30 columns, its second tab active
#   strip         a horizontal bar of the first three tabs, 60 columns
#   strip_shared  of the first nine in 100 columns with the last active, so
#                 no other tab has more than its share
#   strip_long    of all thirteen in 200 columns, tab 9 active
#   strip_crowded of all thirteen in 72 columns, tab 9 active: a share too
#                 small for the air round an index alone
#   strip_deck    of all thirteen in 84 columns, tab 9 active: the Steam
#                 Deck's width
#   strip_tight   of all thirteen in 62 columns, tab 9 active: every column
#                 taken
#   strip_spare   the same in 66 columns: four to spare
#   strip_bare    of the tabs in BARE, 42 columns, tab 3 active: two shells at
#                 their prompts in beta, then two titled tabs in delta, the
#                 first tab's columns holding its label or its air and not both
#   strip_one     of the first alone
#   strip_plus    strip, with the `+` tab kitty adds after the last
#   strip_overflow  of all thirteen in 20 columns: kitty stops where the next
#                 tab has no room, with an ellipsis
#   deep, strip_deep      of the tabs in DEEP_TABS, whose titles are a deep
#                 path as kitty's zsh integration shortens it: 16 rows, and
#                 60 columns
#   glyphs, strip_glyphs  of the tabs in GLYPH_TABS, whose text is more than
#                 a code point a cell: 24 rows, and 100 columns
#   strip_plus_long  of PLUS_LONG_TABS beside kitty's own tab, 40 columns
#   strip_revoked of REVOKED_TABS, 29 columns, tab 4 active
#   strip_dragged strip with a window dragged over its third tab, which
#                 kitty hands over active too, and kitty's own tab
#   strip_dragged_last  of all thirteen in 53 columns with a window dragged
#                 over the last: kitty widens the last tab it hands over
#                 active, not the first
#   strip_crammed of all thirteen in 43 columns, tab 13 active: fewer than
#                 the tabs at their fewest
#   strip_rang, strip_rang_both  of RANG_TABS, 14 and 22 columns
#   strip_emoji_bell  the same in 13 columns, tab 2 active, under kitty's
#                 default bell
#   strip_no_bell of RANG_TABS in 60 columns with no bell_on_tab
#   strip_odd     of ODD_TABS, 60 columns
#   strip_counted of the first two of MARKS_TABS, 13 columns
#   strip_idle    of the first six in 72 columns, tab 2 active
#   strip_named   of NAMED_TABS, 60 columns
#   strip_lone    of LONE_TABS, 100 columns
#   unread, strip_unread  of the tabs in UNREAD_TABS, two of whose reports
#                 kitty cannot read: 24 rows, and 100 columns
#   unreported, strip_unreported  the same of UNREPORTED_TABS
#   titled, strip_titled  of TITLED_TABS, whose titles the drawer reads as
#                 a path: 8 rows, and 60 columns
#
# Those from unread on are drawn as kitty's load_custom_draw_tab hands the
# drawer over: a tab whose drawing raises is drawn in kitty's fade style.
# Every other bar is drawn bare, so a drawer that raises draws none of them. A
# shell's report is held as kitty holds it, as bytes.
#
# A bar is answered seven times: `<bar>` its rows of text; `<bar>_ink` the
# same rows with `{rrggbb}` before every run of cells, unbroken by a space,
# that share a foreground; `<bar>_bold` the text with every cell that is not
# bold blanked, and `<bar>_italic` with every cell that is not slanted;
# `<bar>_fill` every cell, spaces included, with `[rrggbb]` before every run
# that shares a background, `[-]` for kitty's default; `<bar>_line` every cell
# with `<rrggbb>` before every run underlined in that colour, `<fg>` before
# one underlined in its text's, and `<->` before every run that is not; and
# `<bar>_tabs` where kitty put each tab, `N first-last`, by row from 0 in a
# vertical bar and by column in a horizontal one. `labels` is tall's label
# rows as `<bar>_fill` writes them, each behind the number of the tab that
# drew it. `snug_first` is the rows of snug's first tab, top to bottom, as one
# entry, and `plus_last` the last two rows of plus. `asked` is how many
# processes are asked their command, which says whether a tab is behind ssh,
# by four redraws of the thirteen tabs, each a shell and a helper: a first, a
# second at once, a third a quarter second short of the five an answer is
# kept, and a fourth at them; every tab is measured and drawn by each.
# `accounts_asked` is how many of the tabs' foreground commands those redraws
# read for their environment. `reused` is whether the first tab carries an
# account's dot, by three redraws: its command holds a session, its shell is
# back in the foreground, and five seconds on a command with no session has
# taken the first one's pid. `accounts` is the mark the drawer's own reading
# of a process's environment gives each of ENVIRONMENTS, run on a child
# process started with it: `<name> <rrggbb>`, `-` for no mark. `rails` is the
# rows of tall and of snug that carry a rail, as ranges. `steady` is tall_tabs
# where tall_inner_tabs agrees and `N moves` where it does not, then how many
# hold and over how many rows; `owned` answers `<bar> every row` for each bar
# the drawer owns whose tabs cover every row, and otherwise names the first
# row kitty kept: a blank between tabs, or one below the last. `edges` answers
# `<bar> every row` for each of those bars whose rows all end in the card's
# right gutter, in the last column on the terminal's colour, and otherwise
# names the first that does not; then `<N> columns every row`, or the row, for
# tall at each width under the sliver's. `counted` answers `<bar> every
# row` for each of those bars whose rows kitty draws as wide as the drawer
# counted them, painted again a column wider, and otherwise names the
# first and its width, or says it painted none. `italic` answers
# `<bar> upright` for each bar and strip that is drawn with no slanted
# cell, kitty's own font style for a tab undone. `sides` is `right as left, from <row>` when a bar at
# the right edge is drawn as the left one's, whose first row that is, and
# `drags` `dragged as plus, ending <row>` when kitty's own tab is drawn alike
# for a drag and for the option, plus's last row that. `unreported` is
# `card as unreported` when unread draws text and is drawn as unreported in
# all seven answers, neither raising, and `strip as unreported` the same of
# the strips; otherwise `raised` and the errors' names, `never read` where the
# drawer read neither report kitty cannot, or `differs`. `stale` draws a bar
# of three tabs, then makes the drawer's reading of a foreground group raise
# and draws four, the fourth active: `card fresh` where that draws text and is
# drawn as by the drawer as loaded, its kept state set back, `card stale`
# where not, and `card never read` where the drawer read no foreground group;
# `strip …` the same of a strip. `forms` is the form the thirteen tabs take at
# every height from thirteen rows to forty, `<rows>:<form>`, `-bare` where the
# card has no top edge; `every_height` is a fingerprint of those bars as the
# six answers before `<bar>_tabs` write them, and `every_width` of the strip's
# at every width from 30 columns to 110, with the first tab active and with
# the ninth, each with kitty's own tab and without: what no fixed bar shows is
# a threshold a column or a row over, and these move when any does.
# `strips_at` is the text of those strips STRIPS_AT names, each behind its
# columns and its active tab, and `strips_at_line` their `_line`. `bands` is
# the rows of tall, tall_inner and snug that round the active tab's bands.
# `foreground` runs the drawer's own reading of a window's foreground on a
# real terminal: a child process on a pty of its own, started with an account,
# answers `leader yes` when the drawer finds its group, `group yes` when it
# lists the child in it, and `account <rrggbb>` for the mark it then reads.
# `reads` is how many times one redraw reads the bar, `<kind> N`, for a
# vertical bar and for a strip narrow enough that kitty measures its first tab
# twice. `reaches` is what of the installed kitty the stand-ins here answer in
# its place, each `<module>:<name> found`, or MISSING, or why it is not as
# used: every name of kitty's the drawer, this probe and HELPERS beside the
# drawer import, a function where one calls it; every option of kitty's the
# drawer reads of get_options() or this probe sets; every attribute the drawer
# reads of a StandIn, of the class it stands in for, a function taking the
# stand-in's arguments where the stand-in's is one; HELPER_READS; whether a
# window is dragged where the drawer reads that; `status <name> found` where
# kitty's status_symbol still writes a status as this fixture and the drawer's
# STATUS_INKS spell it; and `copies <fingerprint> found` for the bytecode and
# constants of COPIED, which moves when kitty's does. A name the probe hands
# the drawer kitty's own object for is not listed: when it moves, the drawer
# raises here as in kitty, and every row fails.
# `pins` is what the drawer reads from a tab_hues.json beside it, written
# here as PINS, then as a file that is no JSON, then as JSON that is no
# object: each case named, then `<name> <rrggbb>` for each pin it keeps,
# `none`, or `raised` and the error's name.
import contextlib
import copy
import json
import os
import runpy
import subprocess
import sys
import tempfile
import time

import kitty.tab_bar as kitty_tab_bar
from kitty.config import load_config
from kitty.fast_data_types import DECAWM, LNM, Screen, set_options, split_into_graphemes
from kitty.tab_bar import DrawData, ExtraData, TabBarData, as_rgb, draw_tab_with_fade
from kitty.utils import color_as_int

DRAWER = sys.argv[-1]
HOME = os.path.expanduser('~')
options = load_config(os.path.join(os.path.dirname(DRAWER), 'kitty.conf'))
set_options(options)
# what kitty.conf sets, which a vertical bar here sets again
CONFIGURED_LINES = options.tab_title_max_lines
OS_WINDOW = 1
# per directory: what the shell reported, the oldest foreground process's
# directory, and, behind ssh, the command of the foreground's helper, else False
ALPHA = ('file://probe/srv/alpha', '/srv/helper', False)
BETA = ('file://probe/srv/beta', '/srv/beta', False)
DELTA = ('', '/srv/delta', False)
THETA = ('file://remote/srv/elsewhere', '/srv/theta', ['ssh', 'theta'])
# the same, its ssh named by a path in another case: kitty goes by the name
THETA_SPELLED = THETA[:2] + (['/opt/bin/SSH', 'theta'],)
HOME_DIRECTORY = ('file://probe' + HOME, HOME, False)
NO_DIRECTORY = ('', '', False)
BLOCKED, DONE, FAILED, WORKING = '\uf071  ', '\uf00c  ', '\ue654  ', '\uf110  42% '
# working with no progress reported
WORKING_BARE = '\uf110  '
# a status no kitty state produces
UNKNOWN = 'S  '
PERSONAL, OTHER = 'personal', 'acme'


def tab(where, title='shell', account=None, bell=False, status='', hidden=False):
    return dict(where=where, title=title, account=account, bell=bell, status=status, hidden=hidden)


TABS = (
    tab(ALPHA, account=PERSONAL),
    tab(ALPHA, 'build', bell=True),
    tab(ALPHA, 'tests', OTHER, status=BLOCKED),
    tab(DELTA, '/srv/delta', status=DONE),
    tab(THETA, '/srv/theta', status=UNKNOWN),
    tab(THETA_SPELLED),
    tab(ALPHA, '\u65e5\u672c\u8a9e build'),
    tab(BETA, account=PERSONAL),
    tab(BETA, 'deploy', bell=True, status=WORKING),
    tab(HOME_DIRECTORY, HOME),
    tab(ALPHA, 'logs', PERSONAL, status=FAILED),
    tab(ALPHA, '/srv/alpha'),
    tab(NO_DIRECTORY, account=OTHER),
)
# a run whose first tab is its index alone, which TABS has none of
BARE = (tab(BETA, '/srv/beta'), tab(BETA, '/srv/beta'), tab(DELTA, 'build'), tab(DELTA, 'tests'))
BARE_COLUMNS, BARE_ACTIVE = 42, 3
# Four levels down, where kitty's zsh integration titles a prompt `…/` and
# the path's last three names (`%(4~|…/%3~|%~)`), and behind ssh puts the
# host before that. In bar order: deep alone; beta under a title whose words
# after `…/` begin inside a name, so are no path; deep twice, a group; and
# far, behind ssh.
DEEP_PATH, FAR_PATH = '/srv/a/b/deep', '/srv/a/b/far'
DEEP = ('file://probe' + DEEP_PATH, DEEP_PATH, False)
FAR = ('file://remote/elsewhere', FAR_PATH, ['ssh', 'far'])
DEEP_TITLE = '\u2026/a/b/deep'
DEEP_TABS = (
    tab(DEEP, DEEP_TITLE),
    tab(BETA, '\u2026/rv/beta'),
    tab(DEEP, DEEP_TITLE),
    tab(DEEP, DEEP_TITLE),
    tab(FAR, 'host: \u2026/a/b/far'),
)
DEEP_LINES = 16
# Three directories whose checksums deal one hue, each a group of two, then
# the first again: neighbouring groups, which the drawer deals apart.
GAMMA, OMEGA, IOTA = (('file://probe/srv/' + name, '/srv/' + name, False) for name in ('gamma', 'omega', 'iota'))
DEALT_TABS = tuple(tab(where) for where in (GAMMA, GAMMA, OMEGA, OMEGA, IOTA, IOTA, GAMMA, GAMMA))
DEALT_LINES = 26
# Titles and directories at the edges of what a shell's own path can look
# like, and a bar's own edges. In bar order: a first tab alone in its
# directory, under home, titled as its shell writes that; one whose shell
# reported nothing, its process in a directory macOS spells /private/tmp
# under a title that spells it /tmp; one whose report ends in a slash; two
# with no directory, side by side, which are no group, the first under a
# title exactly as wide as its room; then alpha twice, a later group, whose
# first tab is the active one.
# a title as wide as a 28-column card's title has room, to the cell
FITTING = 'sixteen cells ok'
WORK = ('file://probe' + HOME + '/work', HOME + '/work', False)
PRIVATE = ('', '/private/tmp/build', False)
SLASHED = ('file://probe/srv/zeta/', '/srv/zeta/', False)
EDGE_TABS = (
    tab(WORK, '~/work'),
    tab(PRIVATE, '/tmp/build'),
    tab(SLASHED, '/srv/zeta'),
    tab(NO_DIRECTORY, FITTING),
    tab(NO_DIRECTORY, 'two'),
    tab(ALPHA, 'logs'),
    tab(ALPHA, '/srv/alpha'),
)
EDGE_LINES, EDGE_ACTIVE = 20, 6
# a row short of the tall form: the snug one, under a first tab alone
EDGE_SNUG_LINES = 17
# a tab_hues.json as a hand may leave it: one pin, a colour that is none, a
# value that is no text, and a colour with more after it
PINS = '{"alpha": "#d65d0e", "beta": "yellow", "theta": 5, "zeta": "#d65d0ezz"}'
PINNED = 0xD65D0E
# a tab the bar's filter hides, between two in one directory: what kitty draws is a group of two
FILTERED_TABS = (tab(ALPHA, 'one'), tab(BETA, 'hidden', hidden=True), tab(ALPHA, 'two'))
FILTERED_LINES = 8
# statuses several windows share, as kitty 0.51.1's status_symbol counts them
COUNTED_BLOCKED, COUNTED_WORKING = '\uf071  2 ', '\uf110  3 42% '
# and a program working with no progress to report
MARKS_TABS = (tab(DELTA, 'review', status=COUNTED_BLOCKED), tab(BETA, 'deploy', status=COUNTED_WORKING), tab(ALPHA, 'build', status=WORKING_BARE))
MARKS_LINES = 9
# a strip of them with a cell for the second's one glyph
COUNTED_COLUMNS = 13
# the card's columns in which the second's percentage just fits after its marks
MARKS_EDGE_COLUMNS = 17
# more tabs than a bar has rows, or a strip has columns
OVERFLOW_LINES, OVERFLOW_COLUMNS = 9, 20
# Text kitty places by the grapheme, not the code point: a flag, a skin tone
# and a family, each several code points in two cells; an accent that joins
# its letter; and characters with no cell at all, which a tab's title set by
# hand can hold. In bar order: a group whose directory's name holds the flag;
# a directory named with the accent, alone under its path; then delta four
# times, a group, its titles the rest, the second holding a session, whose
# dot stands past its title; and once more under a title with no cell in it.
# The first delta tab is active.
FLAG, THUMB, FAMILY = '\U0001f1ec\U0001f1ea', '\U0001f44d\U0001f3fd', '\U0001f468\u200d\U0001f469\u200d\U0001f467'
ACCENTED = 'cafe\u0301'
FLAG_PATH, ACCENT_PATH = '/srv/' + FLAG + ' geo', '/srv/' + ACCENTED
FLAGGED = ('file://probe' + FLAG_PATH, FLAG_PATH, False)
ACCENT = ('file://probe' + ACCENT_PATH, ACCENT_PATH, False)
GLYPH_TABS = (
    tab(FLAGGED, 'build'),
    tab(FLAGGED, 'tests'),
    tab(ACCENT, ACCENT_PATH),
    tab(DELTA, FLAG + ' ' + THUMB + ' ' + FAMILY + ' a title past the end of its row'),
    tab(DELTA, THUMB + ' up', PERSONAL),
    tab(DELTA, ACCENTED + ' au lait'),
    tab(DELTA, 'be\x07ll\nfeed\ttab\x1bescape zero\u200bwidth'),
    tab(DELTA, '\x07\u200b'),
)
GLYPH_LINES, GLYPH_ACTIVE, GLYPH_COLUMNS = 24, 4, 100
# Reports kitty keeps and cannot read: a URL urlparse refuses, and a byte no
# UTF-8 decodes, as kitty's zsh integration sends a directory named with an
# escape for one. Neither tab's process has a directory. In bar order: a
# group whose directory, read from its process, holds a byte no UTF-8
# decodes, as Python reads such a name on Linux, a lone surrogate, its
# checksum's hue taken by no neighbour; alpha twice, the first's helper a
# process whose command kitty cannot read, the URL, beta twice, and the
# byte. UNREPORTED_TABS is the same with no report in the two tabs.
BAD_URL = (b'file://[', '', False)
BAD_BYTE = (b'kitty-shell-cwd://probe/srv/caf\xe9', '', False)
UNENCODABLE = ('', '/srv/caf\udce9', False)
# alpha, its helper's command one kitty cannot read: Child.cmdline_of_pid answers []
UNASKED = ALPHA[:2] + ([],)
UNREAD_TABS = (
    tab(UNENCODABLE),
    tab(UNENCODABLE, 'latin'),
    tab(UNASKED, 'one'),
    tab(ALPHA, 'two'),
    tab(BAD_URL, 'bracket'),
    tab(BETA),
    tab(BETA, 'deploy'),
    tab(BAD_BYTE, 'byte'),
)
UNREPORTED_TABS = tuple(dict(spec, where=NO_DIRECTORY) if spec['where'] in (BAD_URL, BAD_BYTE) else spec for spec in UNREAD_TABS)
UNREAD_LINES, UNREAD_COLUMNS = 24, 100
# Titles the drawer reads as a path. In bar order: one set by hand, which
# kitty keeps raw (Tab.set_title at 0.51.1), `~` and a NUL, on which
# os.path.expanduser raises; and a shell's /etc/ssh where its process's
# directory reads /private/etc/ssh.
ETC = ('', '/private/etc/ssh', False)
TITLED_TABS = (tab(ALPHA, '~\x00x'), tab(ETC, '/etc/ssh'))
TITLED_LINES = 8
# Strips a hand-out of columns has gone wrong on. Two long titles beside
# kitty's own tab, which an even share of all the columns left no room.
PLUS_LONG_TABS = (tab(ALPHA, 'a long running command'), tab(BETA, 'another long running command'))
PLUS_LONG_COLUMNS = 40
# alpha, then a run in a directory named in wide characters: three tabs at
# their prompts, one blocked in two windows, one titled a letter, one working.
# With the fourth active, 29 columns gave the sixth's status a cell and took
# it back.
WIDE = ('file://probe/srv/\u65e5\u672c', '/srv/\u65e5\u672c', False)
REVOKED_TABS = (
    tab(ALPHA, '/srv/alpha'),
    tab(WIDE, '/srv/\u65e5\u672c'),
    tab(WIDE, '/srv/\u65e5\u672c'),
    tab(WIDE, '/srv/\u65e5\u672c', status=COUNTED_BLOCKED),
    tab(WIDE, 'a'),
    tab(WIDE, '\xe9t\xe9', status=WORKING),
)
REVOKED_COLUMNS, REVOKED_ACTIVE = 29, 4
# a tab that rang and is blocked, between two others: in 14 columns it has a
# cell for one glyph, in 22 for both, and in 13, active, it is drawn under
# kitty's default bell, two cells wide
RANG_TABS = (tab(BETA, 'build'), tab(DELTA, 'review', bell=True, status=BLOCKED), tab(BETA, 'deploy'))
RANG_COLUMNS, RANG_BOTH_COLUMNS, RANG_EMOJI_COLUMNS = 14, 22, 13
# kitty's default bell, two cells wide, and none at all
EMOJI_BELL, NO_BELL = '\U0001f514 ', ''
# a run in a directory whose name holds an accent of two code points, an
# escape and a line feed
ODD_PATH = '/srv/cafe\u0301\x1b[31m\n'
ODD = ('', ODD_PATH, False)
ODD_TABS = (tab(ODD, 'build'), tab(ODD, 'tests'))
# the tabs at their fewest are more than the strip's columns
CRAMMED_COLUMNS = 43
# the thirteen with a window dragged over the last, where widening the first
# active tab and not the last draws another
DRAGGED_LAST_COLUMNS = 53
# the first six with the second active, where a search held to the even
# length left three columns idle that the fifth's label and title can take
IDLE_TABS, IDLE_COLUMNS = 6, 72
# Text that is easiest to place wrong on the card. In bar order: titles that
# open with a code point kitty joins to the cell before it, though alone it
# has cells of its own: a skin tone and a dakuten, then a halfwidth one
# after a letter and a character with no cell; a tab alone in a directory
# whose name opens with one; three runs, under a name
# of twelve accents of two code points each, under nvim with each title
# `vim`, which ends that name, and under ODD's name; and twelve flags, each
# of a flag's two code points after a character with no cell, which kitty's
# split pairs wrong.
FLAGS_APART = '\x07\U0001f1ec\x07\U0001f1ea' * 12
TONED_PATH, ACCENTS_PATH, NVIM_PATH = '/srv/\U0001f3fdtone', '/srv/' + 'e\u0301' * 12, '/srv/nvim'
TONED, ACCENTS, NVIM = (('file://probe' + path, path, False) for path in (TONED_PATH, ACCENTS_PATH, NVIM_PATH))
JOINED_TABS = (
    tab(DELTA, '\U0001f3fd up'),
    tab(BETA, '\u3099 voiced'),
    tab(ALPHA, 'half\x07\uff9e way'),
    tab(TONED, TONED_PATH),
    tab(ACCENTS, 'one'),
    tab(ACCENTS, 'two'),
    tab(NVIM, 'vim'),
    tab(NVIM, 'vim'),
    tab(ODD, 'build'),
    tab(ODD, 'tests'),
    tab(BETA, FLAGS_APART),
)
JOINED_LINES = 30
# Text kitty draws wider or narrower than its code points' widths say. In
# bar order: a title opening with a skin tone and an emoji variation
# selector, which widen the cell before it; a letter whose variation
# selector and Thai vowel widen its cell; a title ending in a prepended
# mark, which joins the cell after it; a prepended mark whose Thai vowel
# joins and widens its cell, under an accent; a flag after a character with
# no cell, which kitty then draws as its two halves; a title whose room ends
# at a prepended mark before a line separator, which kitty gives a cell of
# its own; and a tab alone in a directory whose name opens with the tone
# and selector. And a strip of 30 columns: the letter, its selector and
# vowel in a long title, then an active tab.
VS_TONE = '\U0001f3fb\ufe0f'
WIDENED_PATH = '/srv/' + VS_TONE + 'tone'
WIDENED = ('file://probe' + WIDENED_PATH, WIDENED_PATH, False)
WIDENED_TABS = (
    tab(DELTA, VS_TONE + ' up'),
    tab(DELTA, 'a\ufe0f\u0e33 wider'),
    tab(DELTA, 'ends \u0d4e'),
    tab(DELTA, '\u0d4e\u0e33\u0301 after'),
    tab(DELTA, 'x\u200b\U0001f1ec\U0001f1ea flag'),
    tab(DELTA, 'x' * (len(FITTING) - 2) + '\u0d4e\u2028 past'),
    tab(WIDENED, WIDENED_PATH),
)
WIDENED_LINES = 20
STRIP_WIDENED_TABS = (tab(DELTA, 'a\ufe0f\u0e33 a title past its room'), tab(BETA, 'deploy'))
STRIP_WIDENED_COLUMNS = 30
# a run whose shell reports a trailing slash, its name pinned
SLASHED_TABS, SLASHED_LINES = (tab(SLASHED), tab(SLASHED)), 7
# Groups in bar order oak, ivy, fir, elm, oak, ivy, elm: oak, ivy and fir
# take three hues by checksum, and elm stands beside all three.
OAK, IVY, FIR, ELM = (('file://probe/srv/' + name, '/srv/' + name, False) for name in ('oak', 'ivy', 'fir', 'elm'))
HUED_OUT_TABS = tuple(tab(where) for where in (OAK, OAK, IVY, IVY, FIR, FIR, ELM, ELM, OAK, OAK, IVY, IVY, ELM, ELM))
HUED_OUT_LINES = 22
# the narrowest card with room for the account's dot
SLIM_COLUMNS = 9
# a run whose directory's name is wider than a strip's label
NAMED = ('file://probe/srv/plumage-dev-box', '/srv/plumage-dev-box', False)
NAMED_TABS = (tab(NAMED, 'build'), tab(NAMED, 'tests'))
# ten tabs, each alone: the ninth is the last cmd+N reaches
LONE_TABS = (tab(ALPHA, 'a'), tab(DELTA, 'd')) * 5
WIDE_COLUMNS = 100
# the tabs of the bar being drawn, which the stand-ins answer from
SHOWN = []
# and the stand-in for kitty's boss that holds them
BOSS = []
FIRST, INNER = 1, 9
# the sizes `forms`, `every_height` and `every_width` run over
TALLEST_LINES, NARROWEST_COLUMNS, WIDEST_COLUMNS = 40, 30, 110
# of those strips, by columns and active tab, the ones `strips_at` answers:
# where a hand-out of columns goes wrong a cell over and no fixed strip shows it
STRIPS_AT = ((30, FIRST), (30, INNER), (47, INNER), (50, FIRST), (54, INNER), (70, FIRST))
# the tall bar's rows, which most bars here share
TALL_LINES = 37
# the fewest rows the thirteen tabs take in the tall form, its top edge among them
TALL_EXACT_LINES = 35
# kitty makes a vertical bar the title's length and 8 cells wide; with no
# length set the bars here are as wide as this one's
UNSET_COLUMNS = 28
COLUMNS = options.tab_title_max_length + 8 if options.tab_title_max_length > 0 else UNSET_COLUMNS
NARROW_COLUMNS = 12
SLIVER_COLUMNS = 6
STRIP_TABS = 3
SHARED_TABS, SHARED_COLUMNS = 9, 100
LONG_COLUMNS = 200
CROWDED_COLUMNS = 72
# the Steam Deck's strip
DECK_COLUMNS = 84
# no column to spare: a mark with no cell of its own stays without one
TIGHT_COLUMNS = 62
# four columns to spare: two marks' worth, or a stub of one title
SPARE_COLUMNS = 66
# a strip narrow enough that kitty measures its first tab a second time
REMEASURED_TABS, REMEASURED_COLUMNS = 3, 30
# alpha's run, then delta and one theta: two tabs alone, side by side
PACKED_TABS = 5
ROW_COLUMNS = 60
# kitty's default tab_title_max_lines
DEFAULT_LINES = 1
# tab_title_max_lines above any bar here: the drawer owns every row
OWNED_LINES = 99
CELL_WIDTH, CELL_HEIGHT = 10, 20
DEFAULT = '-'
# an underline kitty draws in the text's own colour
TEXT_COLOUR = 'fg'
# A tab's foreground group is its number and holds two processes: a shell,
# numbered as the group, and a helper. kitty tells ssh by its command's name,
# whatever its directory or case.
HELPER = 100
SHELL_COMMAND = ['-zsh']
# the pids asked their command, those read for their environment, and the drawer's clock, in seconds
ASKED, READ = [], []
# whether a window is being dragged by its title bar
DRAGGED = [False]
# far from zero, as a monotonic clock is
CLOCK = [1000.0]
# The seconds an answer is to be kept, stated here and not read from the
# drawer, whose own number is what `asked` tests; and a step short of them.
ANSWER_KEPT, ANSWER_STEP = 5, 0.25
# whose session each foreground command holds, by its pid
ACCOUNTS = {}
# a shell's pid, which holds no session, and the dot a session's tab carries
SHELL_PID = 50
ACCOUNT_DOT = '\u2022'
# CSHIP_ACCOUNT as a launcher may leave it, each beside what the drawer should
# make of it: a named account, the personal one, and four that name none
ENVIRONMENTS = (
    ('other', '{"organization_name": "acme"}'),
    ('personal', '{"organization_name": "personal"}'),
    ('unnamed', '{"email": "someone"}'),
    ('empty', '{"organization_name": ""}'),
    ('garbled', 'not json'),
    ('unset', None),
)
# The process each is read from. macOS hides a system binary's environment
# from its own user, so the one binary certain to be here and not Apple's is
# kitty's, run in the one form that opens no window and reaches no instance:
# `+runpy` and this line, a script, and a last word. Never another form.
RUNPY = 'import sys; exec(open(sys.argv[-2]).read(), globals())'
IDLER = 'import time\ntime.sleep(30)\n'
ENVIRONMENT_WAIT = 2.0
# A variable only such a child is given. Between its fork and its exec a child
# has this process's environment, and under Claude Code that holds an
# account of its own: the child is read only once it carries this.
CHILD_MARK = 'KITTY_TABS_PROBE_CHILD'


def started(pid):
    "wait, a while at most, for the process to be the child it was started as"
    from kitty.child import environ_of_process

    patience = time.monotonic() + ENVIRONMENT_WAIT
    while time.monotonic() < patience:
        try:
            if CHILD_MARK in environ_of_process(pid):
                return
        except Exception:
            pass
        time.sleep(0.01)


class StandIn:
    "a stand-in for an object of kitty's, the class `kitty` names: each attribute the drawer reads of one is noted in LEANT, for `reaches`"

    kitty = ''

    def __getattribute__(self, name):
        if sys._getframe(1).f_globals is drawer:
            LEANT.add((type(self), name))
        return object.__getattribute__(self, name)


class Child(StandIn):
    kitty = 'kitty.child:Child'
    child_fd = None

    def __init__(self, helper):
        self.helper = helper

    def cmdline_of_pid(self, pid):
        ASKED.append(pid)
        return self.helper if self.helper is not False and pid >= HELPER else SHELL_COMMAND


class Reported(StandIn):
    "kitty keeps a report as the bytes the shell sent, and None before one (Screen.last_reported_cwd); each read is noted in REPORTS_READ"

    kitty = 'kitty.fast_data_types:Screen'

    def __init__(self, url):
        self.report = (url.encode() if isinstance(url, str) else url) or None

    @property
    def last_reported_cwd(self):
        REPORTS_READ.append(self.report)
        return self.report


class Window(StandIn):
    kitty = 'kitty.window:Window'

    def __init__(self, spec):
        reported, self.oldest, helper = spec['where']
        self.child = Child(helper)
        self.screen = Reported(reported)

    def get_cwd_of_child(self, oldest=False):
        return self.oldest if oldest else '/srv/newest'


class Tab(StandIn):
    kitty = 'kitty.tabs:Tab'
    # what kitty's own title template reads, for a tab drawn in its fade style
    last_focused_window_with_progress_id = 0

    def __init__(self, tab_id, spec):
        self.id, self.active_window, self.hidden, self.spec = tab_id, Window(spec), spec['hidden'], spec
        # the drawer asks for the account by the foreground command's pid: the tab's number stands in
        self.active_window.pid = tab_id

    def data_for_tab_bar(self, is_active):
        "what kitty's bar is told of the tab, as Tab.data_for_tab_bar builds it"
        return TabBarData(title=self.spec['title'], is_active=is_active, needs_attention=self.spec['bell'], tab_id=self.id, os_window_id=OS_WINDOW)


class Manager(StandIn):
    kitty = 'kitty.tabs:TabManager'

    def __init__(self, active, target=0):
        self.tabs = [Tab(n, spec) for n, spec in enumerate(SHOWN, start=1)]
        self.active_tab = next((t for t in self.tabs if t.id == active), None)
        self.window_drag_target_tab_id = target

    @property
    def tabs_to_be_shown_in_tab_bar(self):
        "the tabs kitty draws, which tab_bar_filter can make fewer than it holds, the active one always"
        return [t for t in self.tabs if t is self.active_tab or not t.hidden]

    @property
    def tab_bar_data(self):
        "what kitty hands the bar, as TabManager.tab_bar_data builds it: the tab a dragged window is over is active too, and kitty's own tab comes last"
        at, target = self.active_tab, self.window_drag_target_tab_id
        tabs = tuple(t.data_for_tab_bar(t is at or t.id == target) for t in self.tabs_to_be_shown_in_tab_bar)
        if DRAGGED[0] or options.tab_bar_show_new_tab_button:
            tabs += (TabBarData(title='+', is_active=target == -1, os_window_id=OS_WINDOW),)
        return tabs


class Boss(StandIn):
    kitty = 'kitty.boss:Boss'

    class mappings:
        "what kitty's own title template reads, for a tab drawn in its fade style"

        current_keyboard_mode_name = ''

    def __init__(self, active, target=0):
        self.manager = Manager(active, target)
        self.os_window_map = {OS_WINDOW: self.manager}

    def tab_for_id(self, tab_id):
        return next((t for t in self.manager.tabs if t.id == tab_id), None)


class Accessor(StandIn):
    kitty = 'kitty.tab_bar:TabAccessor'

    def __init__(self, tab_id):
        self.program_status = SHOWN[tab_id - 1]['status'] if 1 <= tab_id <= len(SHOWN) else ''


draw_tab = runpy.run_path(DRAWER)['draw_tab']
drawer = draw_tab.__globals__
# the drawer's own, before the stand-ins: `accounts` and `foreground` run them on real processes
REAL = {name: drawer.get(name) for name in ('_foreground', '_group', '_account_of')}
drawer['TabAccessor'] = Accessor
drawer['_foreground'] = lambda window: window.pid
drawer['_account_of'] = lambda pid: READ.append(pid) or ACCOUNTS.get(pid)
drawer['_group'] = lambda group: [group, group + HELPER]
drawer['monotonic'] = lambda: CLOCK[0]
# what kitty's get_window_being_dragged answers: the window, whether it is dragged by its title bar, and where
drawer['get_window_being_dragged'] = lambda: (OS_WINDOW, DRAGGED[0], 0.0, 0.0)
drawer['_pinned'] = {}
# Each card row the drawer paints, painted again on a line a column wider:
# a bar's screen keeps a row too wide to its columns, so only there does a
# row kitty draws wider than the drawer counted show. By screen painted on,
# the screen kept so its id stays its own, and the rows drawn otherwise.
PAINTED = {}
if '_Cells' in drawer:
    painted = drawer['_Cells'].paint

    def counted(cells, screen, y):
        roomy = Screen(None, 1, cells.columns + 1, 0, CELL_WIDTH, CELL_HEIGHT)
        roomy.reset_mode(DECAWM)
        painted(cells, roomy, 0)
        miscounted = PAINTED.setdefault(id(screen), (screen, []))[1]
        if roomy.cursor.x != cells.columns:
            miscounted.append(f'row {y} is drawn {roomy.cursor.x} wide')
        painted(cells, screen, y)

    drawer['_Cells'].paint = counted
# what the drawer keeps between calls, as loaded: `stale` sets it back
FRESH = {name: value for name, value in drawer.items() if name.startswith('_') and not name.startswith('__') and not callable(value)}
# the name of each error a drawing raised under as_kitty_wraps, and each report the drawer read
RAISED, REPORTS_READ = [], []
# each (stand-in class, attribute) the drawer read
LEANT = set()


def fresh():
    return {name: copy.copy(value) for name, value in FRESH.items()}


@contextlib.contextmanager
def as_kitty_wraps():
    "the drawer as kitty 0.51.1's load_custom_draw_tab hands it over: a tab whose drawing raises is drawn in kitty's fade style"
    global draw_tab
    bare = draw_tab

    def wrapped(*args):
        try:
            return bare(*args)
        except Exception as error:
            RAISED.append(type(error).__name__)
            return draw_tab_with_fade(*args)

    draw_tab = wrapped
    try:
        yield
    finally:
        draw_tab = bare


def draw_data(edge, max_lines):
    'as TabBar.apply_options builds it at kitty 0.51.1'
    sep, trailing, leading = options.tab_separator, 0, 0
    while sep and sep[0] == ' ':
        sep, trailing = sep[1:], trailing + 1
    while sep and sep[-1] == ' ':
        sep, leading = sep[:-1], leading + 1
    values = dict(
        leading_spaces=leading, sep=sep, trailing_spaces=trailing, bell_on_tab=options.bell_on_tab, alpha=options.tab_fade,
        active_fg=options.active_tab_foreground, active_bg=options.active_tab_background,
        inactive_fg=options.inactive_tab_foreground, inactive_bg=options.inactive_tab_background,
        default_bg=options.tab_bar_background or options.background, title_template=options.tab_title_template,
        active_title_template=options.active_tab_title_template, tab_activity_symbol=options.tab_activity_symbol,
        powerline_style=options.tab_powerline_style, tab_bar_edge=edge, max_tab_title_length=options.tab_title_max_length,
        max_tab_title_lines=max_lines, wrap_width=0, os_window_id=OS_WINDOW,
    )
    return DrawData(**{field: values[field] for field in DrawData._fields})


def bar_screen(lines, columns, is_vertical):
    "the bar's screen as TabBar.layout leaves it: nothing wraps, and in a vertical bar a line feed returns to the row's start"
    screen = Screen(None, lines, columns, 0, CELL_WIDTH, CELL_HEIGHT)
    screen.color_profile.default_fg = options.inactive_tab_foreground
    screen.color_profile.default_bg = options.tab_bar_background or options.background
    screen.reset_mode(DECAWM)
    if is_vertical:
        screen.set_mode(LNM)
    return screen


def tabs_for(count, active, specs=TABS, target=0):
    SHOWN[:] = specs[:count]
    ACCOUNTS.clear()
    ACCOUNTS.update({n: spec['account'] for n, spec in enumerate(SHOWN, start=1)})
    boss = Boss(active, target)
    # the drawer's and kitty's own: a tab drawn in kitty's fade style reads it too
    drawer['get_boss'] = kitty_tab_bar.get_boss = lambda: boss
    # the drawer remembers an account and a command by pid, and a tab's
    # number is one fixture's; a drawer --prove has emptied remembers none
    drawer.get('_accounts', {}).clear()
    drawer.get('_commands', {}).clear()
    BOSS[:] = [boss]
    return list(boss.manager.tab_bar_data)


def vertical(lines, columns=COLUMNS, max_lines=OWNED_LINES, active=FIRST, new_tab=False, count=None, specs=TABS, edge='left', dragged=False):
    'TabBar.update_vertical at kitty 0.51.1, aligned to the start: the screen and where each tab landed'
    # kitty adds its own tab for the option or while a window is dragged by its title bar
    options.tab_title_max_lines, options.tab_bar_show_new_tab_button, DRAGGED[0] = max_lines, new_tab, dragged
    set_options(options)
    data, base = tabs_for(len(specs) if count is None else count, active, specs), draw_data(edge, max_lines)
    screen = bar_screen(lines, columns, True)
    screen.cursor.x = screen.cursor.y = 0
    screen.erase_in_display(2, False)
    if not data:
        return screen, []
    max_tab_length = max(1, columns - 1)
    max_tab_lines = max(1, min(max(1, max_lines), lines))
    wrap = options.tab_title_wrap
    wrap_width = max_tab_length if wrap < 0 else min(wrap, max_tab_length)

    def draw_one(i, t, row, for_layout, height=0):
        screen.cursor.bg, screen.cursor.fg = as_rgb(base.tab_bg(t)), as_rgb(base.tab_fg(t))
        screen.cursor.bold, screen.cursor.italic = options.active_tab_font_style if t.is_active else options.inactive_tab_font_style
        for line in range(row, min(lines, row + height)):
            screen.cursor.x, screen.cursor.y = 0, line
            screen.draw(' ' * columns)
        screen.cursor.x, screen.cursor.y = 0, row
        extra = ExtraData()
        extra.prev_tab = data[i - 1] if i else None
        extra.next_tab = data[i + 1] if i + 1 < len(data) else None
        extra.for_layout = for_layout
        draw_tab(base._replace(max_tab_title_lines=min(max_tab_lines, lines - row), wrap_width=wrap_width), screen, t, 0, max_tab_length, i + 1, True, extra)
        return min(max_tab_lines, max(1, screen.cursor.y - row + 1))

    heights = [draw_one(i, t, 0, True) for i, t in enumerate(data)]
    screen.cursor.x = screen.cursor.y = 0
    screen.erase_in_display(2, False)

    def fitting(budget, spacing):
        n = total = 0
        for height in heights:
            needed = height + (spacing if n else 0)
            if total + needed > budget:
                break
            total, n = total + needed, n + 1
        return n

    spacing = 1
    shown = fitting(lines, spacing)
    if shown < len(data):
        spacing = 0
        shown = fitting(lines, spacing)
    ellipsis = shown < len(data) and lines > 1
    if ellipsis:
        # a row for the ellipsis, unless no tab would then fit
        fit = fitting(lines - 1, spacing)
        shown, ellipsis = (fit, True) if fit else (shown, False)

    row, extents = 0, []
    for i, t in enumerate(data[:shown]):
        row += spacing if i else 0
        draw_one(i, t, row, False, heights[i])
        extents.append((row, heights[i]))
        row += heights[i]
    if ellipsis:
        screen.cursor.x, screen.cursor.y = 0, row
        screen.cursor.reset_display_attrs()
        screen.cursor.bg, screen.cursor.fg = as_rgb(color_as_int(base.default_bg)), as_rgb(0xFF0000)
        screen.erase_in_line(2, False)
        screen.draw('\u2026')
    return screen, extents


def horizontal(count, columns=ROW_COLUMNS, active=FIRST, specs=TABS, new_tab=False, target=0, bell=None, dragged=False):
    'TabBar.update_horizontal at kitty 0.51.1 for a custom drawer, aligned to the start: the screen and where each tab landed'
    options.tab_title_max_lines, options.tab_bar_show_new_tab_button, DRAGGED[0] = CONFIGURED_LINES, new_tab, dragged
    set_options(options)
    data, base = tabs_for(count, active, specs, target), draw_data('bottom', 1)
    if bell is not None:
        base = base._replace(bell_on_tab=bell)
    screen = bar_screen(1, columns, False)
    extra = ExtraData()
    last_tab = data[-1] if data else None

    def draw_one(i, t, extents, limit):
        extra.prev_tab = data[i - 1] if i else None
        extra.next_tab = data[i + 1] if i + 1 < len(data) else None
        screen.cursor.bg, screen.cursor.fg = as_rgb(base.tab_bg(t)), as_rgb(base.tab_fg(t))
        screen.cursor.bold, screen.cursor.italic = options.active_tab_font_style if t.is_active else options.inactive_tab_font_style
        before = screen.cursor.x
        end = draw_tab(base, screen, t, before, limit, i + 1, t is last_tab, extra)
        screen.cursor.bg = screen.cursor.fg = 0
        # kept before the stop below, so the tab the ellipsis follows has its extent
        extents.append((before, end))
        if not extra.for_layout and t is not last_tab and screen.cursor.x > columns - limits[i + 1]:
            # no room for the next tab
            screen.cursor.x = columns - 2
            screen.cursor.bg, screen.cursor.fg = as_rgb(color_as_int(base.default_bg)), as_rgb(0xFF0000)
            screen.draw(' \u2026')
            raise StopIteration

    share = max(1, columns // max(1, len(data)) - 1)
    ideal, limits, overhangs, cut = [0] * len(data), [share] * len(data), [0] * len(data), []
    active_at = 0
    extra.for_layout = True
    for i, t in enumerate(data):
        screen.cursor.x = 0
        draw_one(i, t, [], max(1, columns - 2))
        ideal[i] = max(1, screen.cursor.x)
        if t.is_active:
            active_at = i
        if ideal[i] < share:
            limits[i] = ideal[i]
        elif ideal[i] > share:
            cut.append(i)

    # a column of slack for each tab cut, as kitty leaves a custom drawer
    margin = len(cut)
    free = columns - margin - sum(min(pair) for pair in zip(ideal, limits))
    for i in cut:
        if free <= 0:
            break
        screen.cursor.x = start = min(i, 1)
        draw_one(i, data[i], [], share)
        overhangs[i] = max(0, screen.cursor.x - start - share)
        free -= min(overhangs[i], ideal[i] - limits[i])

    def left():
        return columns - margin - sum(min(ideal[i], limits[i] + overhangs[i]) for i in range(len(data)))

    if data and left() > 0:
        if ideal[active_at] > limits[active_at]:
            limits[active_at] += min(left(), ideal[active_at] - limits[active_at])
        while (spare := left()) > 0:
            wanting = [i for i in range(len(data)) if ideal[i] > limits[i]]
            if not wanting:
                break
            each, rest = divmod(spare, len(wanting))
            for n, i in enumerate(wanting):
                limits[i] = min(ideal[i], limits[i] + each + (n < rest))

    screen.cursor.x = 0
    screen.erase_in_line(2, False)
    extra.for_layout = False
    extents = []
    for i, t in enumerate(data):
        try:
            draw_one(i, t, extents, limits[i])
        except StopIteration:
            break
    screen.erase_in_line(0, False)
    return screen, extents


def asked(lines):
    'how many processes each of four redraws asks its command, and how many its environment: a first, a second at once, a third just short of ANSWER_KEPT seconds on, a fourth at them'
    data, base = tabs_for(len(TABS), FIRST), draw_data('left', OWNED_LINES)
    screen = bar_screen(lines, COLUMNS, True)
    commands, environments = [], []
    for wait in (0, 0, ANSWER_KEPT - ANSWER_STEP, ANSWER_STEP):
        CLOCK[0] += wait
        ASKED.clear()
        READ.clear()
        # every tab measured, then drawn: the bar is read when tab 1 is measured, an account when a tab is drawn
        for for_layout in (True, False):
            for at, t in enumerate(data):
                extra = ExtraData()
                extra.prev_tab, extra.next_tab, extra.for_layout = data[at - 1] if at else None, data[at + 1] if at + 1 < len(data) else None, for_layout
                screen.cursor.x = screen.cursor.y = 0
                draw_tab(base, screen, t, 0, COLUMNS - 1, at + 1, True, extra)
        commands.append(len(ASKED))
        environments.append(len(READ))
    return [' '.join(map(str, commands))], [' '.join(map(str, environments))]


def reused(lines):
    "whether the first tab carries an account's dot, by three redraws: its command holds a session; its shell is back in the foreground; and ANSWER_KEPT seconds on, a command with no session has the first one's pid"
    data, base = tabs_for(len(TABS), FIRST), draw_data('left', OWNED_LINES)
    window = BOSS[0].manager.tabs[0].active_window
    session = window.pid
    extra = ExtraData()
    extra.prev_tab, extra.next_tab = None, data[1]
    seen = []
    for pid, account, wait in ((session, PERSONAL, 0), (SHELL_PID, None, 0), (session, None, ANSWER_KEPT)):
        CLOCK[0] += wait
        window.pid = pid
        ACCOUNTS[session] = account
        screen = bar_screen(lines, COLUMNS, True)
        for extra.for_layout in (True, False):
            screen.cursor.x = screen.cursor.y = 0
            draw_tab(base, screen, data[0], 0, COLUMNS - 1, FIRST, True, extra)
        seen.append('dot' if any(ACCOUNT_DOT in str(screen.line(y)) for y in range(lines)) else 'none')
    return [' '.join(seen)]


def accounts():
    "what the drawer's own reading of a process's environment makes of each of ENVIRONMENTS: the mark's colour, or `-` for no mark"
    if REAL['_account_of'] is None:
        return []
    answered = []
    stood_in = drawer['_account_of']
    drawer['_account_of'] = REAL['_account_of']
    variable = drawer['ACCOUNT_VARIABLE']
    with tempfile.TemporaryDirectory() as scratch:
        idler = os.path.join(scratch, 'idler.py')
        with open(idler, 'w') as file:
            file.write(IDLER)
        try:
            for name, value in ENVIRONMENTS:
                env = {k: v for k, v in os.environ.items() if k != variable}
                env[CHILD_MARK] = name
                if value is not None:
                    env[variable] = value
                child = subprocess.Popen([sys.executable, '+runpy', RUNPY, idler, 'idle'], env=env, stdin=subprocess.DEVNULL)
                try:
                    started(child.pid)
                    drawer['_accounts'].clear()
                    window = Window(tab(NO_DIRECTORY))
                    window.pid = child.pid
                    mark = drawer['_account_color'](window)
                finally:
                    child.kill()
                    child.wait()
                answered.append(f'{name} {DEFAULT if mark is None else colour(mark)}')
        finally:
            drawer['_account_of'] = stood_in
    return answered


def reads():
    "how many times a redraw reads the bar: of a vertical bar, and of a strip whose first tab kitty measures twice"
    made, real = [], drawer.get('_make_bar')
    if real is None:
        return []

    def counted(*args):
        made.append(1)
        return real(*args)

    drawer['_make_bar'] = counted
    try:
        counts = []
        for kind, redraw in (('vertical', lambda: vertical(TALL_LINES)), ('horizontal', lambda: horizontal(REMEASURED_TABS, REMEASURED_COLUMNS))):
            redraw()
            made.clear()
            redraw()
            counts.append(f'{kind} {len(made)}')
    finally:
        drawer['_make_bar'] = real
    return counts


# This Mac's helpers, which lie beside the drawer there: the tab watcher, the
# session saver, the gather kitten and the launch wrapper (hosts/mac/kitty/).
# Each imports kitty where the drawer does, and an upgrade that moves what one
# leans on breaks it as quietly as it breaks the bar. Their imports are read
# from them; what they read of kitty's objects past those, which their own
# tests stand in for, is listed: `module:Class.name`.
HELPERS = ('tab_watcher.py', 'session_saver.py', 'gather_tabs.py', 'launch_wrapper.py')
HELPER_READS = (
    'kitty.window:Window.child', 'kitty.window:Window.screen', 'kitty.window:Window.user_vars', 'kitty.window:Window.program_status',
    'kitty.fast_data_types:Screen.last_reported_cwd', 'kitty.child:Child.cwd',
    'kitty.window:Watchers.on_tab_bar_dirty', 'kitty.window:Watchers.on_quit',
    'kitty.tabs:Tab.id', 'kitty.tabs:Tab.active_window', 'kitty.tabs:Tab.__iter__',
    'kitty.tabs:TabManager.tabs', 'kitty.tabs:TabManager.active_tab', 'kitty.tabs:TabManager.tabs_to_be_shown_in_tab_bar',
    'kitty.tabs:TabManager.apply_tab_ordering', 'kitty.tabs:TabManager._set_active_tab', 'kitty.tabs:TabManager.mark_tab_bar_dirty',
    'kitty.tabs:TabManager.__iter__',
    'kitty.boss:Boss.os_window_map', 'kitty.boss:Boss.active_tab_manager', 'kitty.boss:Boss.serialize_state_as_session',
    'kitty.program_status:ProgramStatus.most_urgent', 'kitty.program_status:ProgramStatus.rank', 'kitty.program_status:ProgramStatus.app_for',
    'kitty.program_status:Record.state', 'kitty.program_status:Record.kind',
    'kitty.launch_wrapper:LaunchContext.user_vars', 'kitty.launch_wrapper:LaunchContext.is_default_shell',
)
# kitty's functions whose behaviour this probe copies by hand: `vertical`,
# `horizontal`, `draw_data`, `bar_screen`, the wrapper `as_kitty_wraps`
# copies, and what the stand-in Manager and Tab answer
COPIED = (
    'kitty.tab_bar:TabBar.update_vertical', 'kitty.tab_bar:TabBar.update_horizontal', 'kitty.tab_bar:TabBar.apply_options',
    'kitty.tab_bar:TabBar.layout', 'kitty.tab_bar:load_custom_draw_tab', 'kitty.tabs:TabManager.tab_bar_data',
    'kitty.tabs:TabManager.tabs_to_be_shown_in_tab_bar', 'kitty.tabs:Tab.data_for_tab_bar',
)


def reaches():
    "what of the installed kitty the drawer, this probe and the helpers lean on, each `<name> found` or why not; and a fingerprint of what this probe copies"
    import ast
    import dis
    import hashlib
    import importlib
    import inspect

    def imported(path):
        "each name of kitty's the file imports, and whether the file calls it"
        with open(path, encoding='utf-8') as file:
            tree = ast.parse(file.read())
        called = {node.func.id for node in ast.walk(tree) if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)}
        return {
            f'{node.module}:{alias.name}': (alias.asname or alias.name) in called
            for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and (node.module or '').split('.')[0] in ('kitty', 'kittens')
            for alias in node.names
        }

    def options_named(path, store):
        "each of kitty's options the file reads of get_options(), or with store sets on `options`"
        with open(path, encoding='utf-8') as file:
            tree = ast.parse(file.read())
        return {
            node.attr for node in ast.walk(tree) if isinstance(node, ast.Attribute) and (
                isinstance(node.ctx, ast.Store) and isinstance(node.value, ast.Name) and node.value.id == 'options' if store
                else isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name) and node.value.func.id == 'get_options'
            )
        }

    leant = imported(DRAWER)
    if not leant:
        # a drawer that reaches nothing of kitty's has nothing an upgrade can move
        return ['the drawer imports nothing of kitty']
    from_drawer = set(leant)
    here = os.path.dirname(DRAWER)
    for path in [sys.argv[-2]] + [os.path.join(here, name) for name in HELPERS if os.path.isfile(os.path.join(here, name))]:
        for name, calls in imported(path).items():
            leant[name] = leant.get(name, False) or calls

    def resolve(name):
        module, _, path = name.partition(':')
        target = importlib.import_module(module)
        for part in path.split('.'):
            target = getattr(target, part)
        return target

    def assigned(owner, name):
        "whether a function of the class or a base gives its instances the attribute: `self.<name> = …`"
        for klass in owner.__mro__:
            for function in vars(klass).values():
                code = getattr(getattr(function, 'fget', function), '__code__', None)
                before = None
                for instruction in dis.get_instructions(code) if code else ():
                    if instruction.opname == 'STORE_ATTR' and instruction.argval == name and before is not None and before.opname.startswith('LOAD_FAST'):
                        if (before.argval[-1] if isinstance(before.argval, tuple) else before.argval) == 'self':
                            return True
                    before = instruction
        return False

    absent = object()

    def shape(owner, name):
        "'function' or 'attribute', as the class has it or gives it its instances; None when it has it neither way"
        held = inspect.getattr_static(owner, name, absent)
        if held is absent:
            return 'attribute' if assigned(owner, name) else None
        return 'function' if callable(held) and not isinstance(held, (property, type)) else 'attribute'

    def binds(theirs, ours):
        "whether kitty's function takes the arguments the stand-in's is given: its own without defaults, and by name those with"
        try:
            signature = inspect.signature(theirs)
        except (TypeError, ValueError):
            return True
        params = inspect.signature(ours).parameters.values()
        try:
            signature.bind(*[None for p in params if p.default is p.empty], **{p.name: None for p in params if p.default is not p.empty})
        except TypeError:
            return False
        return True

    def verdict(name, wanted=None, ours=None):
        "`found`, or why not: MISSING, or not the function or the attribute it is used as"
        module, _, path = name.partition(':')
        owner, _, attribute = path.rpartition('.')
        try:
            if not owner:
                held = resolve(name)
                return 'found' if wanted != 'function' or callable(held) else 'is no function'
            owner = resolve(f'{module}:{owner}')
            has = shape(owner, attribute)
        except Exception:
            return 'MISSING'
        if has is None:
            return 'MISSING'
        if wanted and has != wanted:
            return f'is no {wanted}'
        if ours is not None and not binds(inspect.getattr_static(owner, attribute), ours):
            return 'takes other arguments'
        return 'found'

    checked = [(name, 'function' if calls else None, None) for name, calls in sorted(leant.items())]
    checked += [(f'kitty.options.types:Options.{name}', None, None) for name in sorted(options_named(DRAWER, False) | options_named(sys.argv[-2], True))]
    for stand_in, name in sorted(LEANT, key=lambda pair: (pair[0].kitty, pair[1])):
        ours = inspect.getattr_static(stand_in, name, None)
        function = inspect.isfunction(ours)
        checked.append((f'{stand_in.kitty}.{name}', 'function' if function else 'attribute', ours if function else None))
    checked += [(name, None, None) for name in HELPER_READS]
    once = {}
    for name, wanted, ours in checked:
        once.setdefault(name, (wanted, ours))
    answered = [f'{name} {verdict(name, wanted, ours)}' for name, (wanted, ours) in once.items()]
    if 'kitty.fast_data_types:get_window_being_dragged' in from_drawer:
        # the drawer reads whether a window is dragged at [1]
        dragged = resolve('kitty.fast_data_types:get_window_being_dragged')()
        answered.append(f"kitty.fast_data_types:get_window_being_dragged()[1] {'found' if isinstance(dragged[1], bool) else 'is no bool'}")

    def canonical(value):
        "a constant as the same text in every process: a frozenset's order is its strings' hashes'"
        if isinstance(value, frozenset):
            return 'frozenset' + repr(sorted(map(canonical, value)))
        if isinstance(value, tuple):
            return repr(tuple(map(canonical, value)))
        return repr(value)

    def code_of(code):
        yield code.co_code
        yield repr(code.co_names).encode()
        for const in code.co_consts:
            if hasattr(const, 'co_code'):
                yield from code_of(const)
            else:
                yield canonical(const).encode()

    digest = hashlib.sha256()
    for name in COPIED:
        function = resolve(name)
        function = getattr(function, 'fget', None) or getattr(function, '__wrapped__', None) or function
        for part in code_of(function.__code__):
            digest.update(part)
    return (
        answered
        + [f"status {name} {'found' if same else 'MISSING'}" for name, same in status_glyphs()]
        + [f'copies {digest.hexdigest()[:16]} found']
    )


def status_glyphs():
    "whether kitty still writes each status as this fixture and the drawer's STATUS_INKS spell it: the drawer colours a status by its glyph"
    try:
        from kitty.program_status import Record, State, status_symbol

        written = {
            'blocked': (status_symbol(Record(state=State.blocked)), BLOCKED),
            'done': (status_symbol(Record(state=State.done)), DONE),
            'failed': (status_symbol(Record(state=State.error)), FAILED),
            'working': (status_symbol(Record(state=State.working, progress=42)), WORKING),
            'working bare': (status_symbol(Record(state=State.working)), WORKING_BARE),
            'counted': (status_symbol(Record(state=State.blocked), 2), COUNTED_BLOCKED),
            'counted working': (status_symbol(Record(state=State.working, progress=42), 3), COUNTED_WORKING),
        }
        inked = {written[name][0].strip() for name in ('blocked', 'done', 'failed')}
        return [(name, kittys == ours) for name, (kittys, ours) in written.items()] + [('inks', set(drawer['STATUS_INKS']) == inked)]
    except Exception:
        return [('glyphs', False)]


def pins():
    "what the drawer makes of a tab_hues.json beside it: PINS, a file that is no JSON, and one that is JSON and no object, each named and then `<name> <rrggbb>` or `none`"
    read = drawer.get('_pinned_hues')
    if read is None:
        return []
    answered = []
    with tempfile.TemporaryDirectory() as scratch:
        beside = os.path.join(scratch, drawer['HUES_FILE'])
        stood, drawer['__file__'] = drawer.get('__file__'), os.path.join(scratch, 'tab_bar.py')
        try:
            for case, text in (('pins', PINS), ('not json', '{"alpha": '), ('not an object', '["alpha", "#d65d0e"]')):
                with open(beside, 'w') as file:
                    file.write(text)
                try:
                    pinned = read()
                except Exception as error:
                    # in kitty the drawer would not load, and every tab is drawn in its fade style
                    answered.append(f'{case} raised {type(error).__name__}')
                    continue
                answered.append(f'{case} ' + (' '.join(f'{name} {colour(hue)}' for name, hue in sorted(pinned.items())) or 'none'))
        finally:
            drawer['__file__'] = stood
    return answered


def pinned_bar(name, lines=TALL_LINES, specs=TABS):
    "a bar drawn with the hue of the directory so named pinned"
    drawer['_pinned'] = {name: as_rgb(PINNED)}
    try:
        return vertical(lines, specs=specs)
    finally:
        drawer['_pinned'] = {}


def foreground():
    "the drawer's own _foreground, _group and _account_of on a child process that leads the foreground of a pty of its own"
    import pty

    real = {name: REAL[name] for name in ('_foreground', '_group', '_account_of') if REAL.get(name) is not None}
    if len(real) < 3:
        return []
    with tempfile.TemporaryDirectory() as scratch:
        idler = os.path.join(scratch, 'idler.py')
        with open(idler, 'w') as file:
            file.write(IDLER)
        env = dict(os.environ)
        env[drawer['ACCOUNT_VARIABLE']], env[CHILD_MARK] = ENVIRONMENTS[1][1], 'foreground'
        pid, master = pty.fork()
        if pid == 0:
            # the one form of the binary that opens no window: see RUNPY
            os.execve(sys.executable, [sys.executable, '+runpy', RUNPY, idler, 'idle'], env)
        stood_in = {name: drawer[name] for name in real}
        drawer.update(real)
        try:
            started(pid)
            window = Window(tab(NO_DIRECTORY))
            window.child.child_fd = master
            leader = drawer['_foreground'](window)
            members = drawer['_group'](leader) if leader else []
            drawer['_accounts'].clear()
            mark = drawer['_account_color'](window)
        finally:
            drawer.update(stood_in)
            os.kill(pid, 9)
            os.waitpid(pid, 0)
            os.close(master)
    return [f"leader {'yes' if leader == pid else 'no'}", f"group {'yes' if pid in members else 'no'}", f'account {DEFAULT if mark is None else colour(mark)}']


def colour(value):
    # a cell's colour is rrggbb << 8 | 2, and 0 is kitty's default
    return f'{value >> 8:06x}' if value & 0xFF == 2 else DEFAULT


def cells(screen, y, halves=False):
    "each cell a character starts in: the character, its foreground, background, boldness, its underline's colour and its slant; with halves, a wide character's second cell too, as no character"
    line = screen.line(y)
    # kitty's line[x] drops the first code point of a wide cell of several
    # (text_at, line.c at 0.51.1): a flag reads as its second half. The row's
    # text keeps them, so a wide cell's text is the grapheme it starts there.
    text, at = str(line), 0
    for x in range(screen.columns):
        # a cell nothing was drawn in holds NUL, whose width kitty cannot say;
        # the second half of a wide one has no width
        held = line[x]
        width = 1 if held == '\0' else line.width(x)
        if not width:
            if not halves:
                continue
            char = ''
        elif width == 2:
            whole = next(iter(split_into_graphemes(text[at:])), held)
            char = whole if whole.endswith(held) else held
        else:
            char = held.strip('\0') or ' '
        at += len(char)
        cursor = line.cursor_from(x)
        # a straight line is kitty's style 1; any other is named after its colour,
        # and a line in no colour of its own is drawn in the text's
        decoration_fg = colour(cursor.decoration_fg) if cursor.decoration_fg else TEXT_COLOUR
        underline = decoration_fg + ('' if cursor.decoration == 1 else f'~{cursor.decoration}') if cursor.decoration else DEFAULT
        yield char, colour(cursor.fg), colour(cursor.bg), bool(cursor.bold), underline, bool(cursor.italic)


def runs(screen, y, key, mark, spaces):
    'the row with mark(value) before every run of cells sharing key(cell); spaces break a run and carry no mark unless counted, and then so does the second cell of a wide character'
    row, run = '', None
    for cell in cells(screen, y, halves=spaces):
        value = key(cell) if spaces or cell[0] != ' ' else None
        if value is not None and value != run:
            row += mark(value)
        row, run = row + cell[0], value
    return row


def answers(screen):
    rows = range(screen.lines)
    return {
        '': [str(screen.line(y)).rstrip() for y in rows],
        '_ink': [runs(screen, y, lambda c: c[1], '{{{}}}'.format, False).rstrip() for y in rows],
        '_bold': [''.join(c[0] if c[3] else ' ' for c in cells(screen, y)).rstrip() for y in rows],
        '_italic': [''.join(c[0] if c[5] else ' ' for c in cells(screen, y)).rstrip() for y in rows],
        '_fill': [runs(screen, y, lambda c: c[2], '[{}]'.format, True) for y in rows],
        '_line': [runs(screen, y, lambda c: c[4], '<{}>'.format, True) for y in rows],
    }


def kept(screen, extents):
    "the first row in no tab's extent, or None"
    # Not told by colour: kitty erases its rows in the cursor's background,
    # which is whatever the last tab measured left there.
    covered = {row for first, height in extents for row in range(first, first + height)}
    return next((y for y in range(screen.lines) if y not in covered), None)


bars = {
    'tall': vertical(TALL_LINES),
    'tall_inner': vertical(TALL_LINES, active=INNER),
    'tall_last': vertical(TALL_LINES, active=len(TABS)),
    'plus': vertical(TALL_LINES, new_tab=True),
    'snug': vertical(33),
    'grouped': vertical(26),
    'packed': vertical(9, count=PACKED_TABS),
    'tight': vertical(20),
    'lines': vertical(15),
    'narrow': vertical(TALL_LINES, NARROW_COLUMNS),
    'low': vertical(TALL_LINES, max_lines=DEFAULT_LINES),
    'exact': vertical(TALL_LINES, max_lines=TALL_LINES),
    'full': vertical(len(TABS)),
    'overflow': vertical(OVERFLOW_LINES),
    'right': vertical(TALL_LINES, edge='right'),
    'filtered': vertical(FILTERED_LINES, specs=FILTERED_TABS),
    'edge': vertical(EDGE_LINES, active=EDGE_ACTIVE, specs=EDGE_TABS),
    'edge_snug': vertical(EDGE_SNUG_LINES, active=EDGE_ACTIVE, specs=EDGE_TABS),
    'dragged': vertical(TALL_LINES, dragged=True),
    'plus_exact': vertical(TALL_EXACT_LINES, new_tab=True),
    'marks': vertical(MARKS_LINES, specs=MARKS_TABS),
    'marks_edge': vertical(MARKS_LINES, MARKS_EDGE_COLUMNS, specs=MARKS_TABS),
    'sliver': vertical(TALL_LINES, SLIVER_COLUMNS),
    'dealt': vertical(DEALT_LINES, specs=DEALT_TABS),
    'deep': vertical(DEEP_LINES, specs=DEEP_TABS),
    'glyphs': vertical(GLYPH_LINES, active=GLYPH_ACTIVE, specs=GLYPH_TABS),
    'joined': vertical(JOINED_LINES, specs=JOINED_TABS),
    'widened': vertical(WIDENED_LINES, specs=WIDENED_TABS),
    'hued_out': vertical(HUED_OUT_LINES, specs=HUED_OUT_TABS),
    'slim': vertical(TALL_LINES, SLIM_COLUMNS),
    'sole': vertical(TALL_LINES, count=1),
}
bars['pinned'] = pinned_bar('alpha')
bars['pinned_slashed'] = pinned_bar('zeta', SLASHED_LINES, SLASHED_TABS)
strips = {
    'strip': horizontal(STRIP_TABS),
    'strip_shared': horizontal(SHARED_TABS, SHARED_COLUMNS, active=SHARED_TABS),
    'strip_long': horizontal(len(TABS), LONG_COLUMNS, active=INNER),
    'strip_crowded': horizontal(len(TABS), CROWDED_COLUMNS, active=INNER),
    'strip_deck': horizontal(len(TABS), DECK_COLUMNS, active=INNER),
    'strip_tight': horizontal(len(TABS), TIGHT_COLUMNS, active=INNER),
    'strip_spare': horizontal(len(TABS), SPARE_COLUMNS, active=INNER),
    'strip_bare': horizontal(len(BARE), BARE_COLUMNS, active=BARE_ACTIVE, specs=BARE),
    'strip_one': horizontal(1),
    'strip_plus': horizontal(STRIP_TABS, new_tab=True),
    'strip_overflow': horizontal(len(TABS), OVERFLOW_COLUMNS),
    'strip_deep': horizontal(len(DEEP_TABS), specs=DEEP_TABS),
    'strip_glyphs': horizontal(len(GLYPH_TABS), GLYPH_COLUMNS, active=GLYPH_ACTIVE, specs=GLYPH_TABS),
    'strip_plus_long': horizontal(len(PLUS_LONG_TABS), PLUS_LONG_COLUMNS, specs=PLUS_LONG_TABS, new_tab=True),
    'strip_revoked': horizontal(len(REVOKED_TABS), REVOKED_COLUMNS, active=REVOKED_ACTIVE, specs=REVOKED_TABS),
    'strip_dragged': horizontal(STRIP_TABS, target=STRIP_TABS, dragged=True),
    'strip_dragged_last': horizontal(len(TABS), DRAGGED_LAST_COLUMNS, target=len(TABS), dragged=True),
    'strip_crammed': horizontal(len(TABS), CRAMMED_COLUMNS, active=len(TABS)),
    'strip_rang': horizontal(len(RANG_TABS), RANG_COLUMNS, specs=RANG_TABS),
    'strip_rang_both': horizontal(len(RANG_TABS), RANG_BOTH_COLUMNS, specs=RANG_TABS),
    'strip_emoji_bell': horizontal(len(RANG_TABS), RANG_EMOJI_COLUMNS, active=2, specs=RANG_TABS, bell=EMOJI_BELL),
    'strip_no_bell': horizontal(len(RANG_TABS), specs=RANG_TABS, bell=NO_BELL),
    'strip_odd': horizontal(len(ODD_TABS), specs=ODD_TABS),
    'strip_counted': horizontal(2, COUNTED_COLUMNS, specs=MARKS_TABS),
    'strip_idle': horizontal(IDLE_TABS, IDLE_COLUMNS, active=FIRST + 1),
    'strip_named': horizontal(len(NAMED_TABS), specs=NAMED_TABS),
    'strip_lone': horizontal(len(LONE_TABS), WIDE_COLUMNS, specs=LONE_TABS),
    'strip_widened': horizontal(len(STRIP_WIDENED_TABS), STRIP_WIDENED_COLUMNS, active=2, specs=STRIP_WIDENED_TABS),
}
# the names of the errors each of these bars raised, and whether it read the reports kitty cannot
raised, unreadable_read = {}, {}
with as_kitty_wraps():
    for name, specs in (('unread', UNREAD_TABS), ('unreported', UNREPORTED_TABS)):
        for bar, kind, drawn in ((name, bars, lambda: vertical(UNREAD_LINES, specs=specs)), ('strip_' + name, strips, lambda: horizontal(len(specs), UNREAD_COLUMNS, specs=specs))):
            RAISED.clear()
            REPORTS_READ.clear()
            kind[bar] = drawn()
            raised[bar] = sorted(set(RAISED))
            unreadable_read[bar] = {BAD_URL[0], BAD_BYTE[0]} <= set(REPORTS_READ)
    bars['titled'] = vertical(TITLED_LINES, specs=TITLED_TABS)
    strips['strip_titled'] = horizontal(len(TITLED_TABS), specs=TITLED_TABS)
LABEL_HOOK = '\u256d'
OWNED_BARS = ('tall', 'tall_inner', 'plus', 'snug', 'grouped', 'packed', 'tight', 'lines', 'narrow', 'full', 'sliver', 'dealt', 'edge', 'deep', 'glyphs', 'joined', 'widened', 'slim')
GUTTER = '\u258c'
# what the card's last column may hold: the gutter, a right corner of the
# card, the opening beside the active tab's bands, or the active tab's own row
RIGHT_EDGE = (GUTTER, '\U0001fbed', '\U0001fbef', '\U0001cd0d', '\U0001cd48', ' ')


def placed(extents):
    return [f'{n} {first}-{first + height - 1}' for n, (first, height) in enumerate(extents, start=1)]


def spanned(extents):
    return [f'{n} {first}-{end - 1}' for n, (first, end) in enumerate(extents, start=1)]


answer = {}
for bar, (screen, extents) in bars.items():
    answer.update({bar + suffix: rows for suffix, rows in answers(screen).items()})
    answer[bar + '_tabs'] = placed(extents)
for bar, (screen, extents) in strips.items():
    answer.update({bar + suffix: rows for suffix, rows in answers(screen).items()})
    answer[bar + '_tabs'] = spanned(extents)

answer['steady'] = [
    first if first == inner else f'{first.split()[0]} moves'
    for first, inner in zip(answer['tall_tabs'], answer['tall_inner_tabs'])
]
held = sum(1 for entry in answer['steady'] if '-' in entry)
answer['steady'].append(f"{held} of {len(bars['tall'][1])} hold, over {sum(height for first, height in bars['tall'][1])} rows")
answer['labels'] = [
    f'{tab.split()[0]} {row.strip()}'
    for tab, (first, height) in zip(answer['tall_tabs'], bars['tall'][1])
    for row in answer['tall_fill'][first : first + height]
    if LABEL_HOOK in row
]
first, height = bars['snug'][1][0]
answer['snug_first'] = [' / '.join(answer['snug'][first : first + height])]
answer['plus_last'] = [' / '.join(answer['plus'][-2:])]
answer['asked'], answer['accounts_asked'] = asked(bars['tall'][0].lines)
answer['reused'] = reused(bars['tall'][0].lines)
answer['accounts'] = accounts()
answer['owned'] = []
for bar in OWNED_BARS:
    row = kept(*bars[bar])
    answer['owned'].append(f'{bar} every row' if row is None else f"{bar} row {row} is kitty's")


def ragged(screen):
    "the first row whose right gutter is not in the bar's last column, on the terminal's colour, or None"
    page = colour(as_rgb(color_as_int(options.background)))
    last = screen.columns - 1
    for y in range(screen.lines):
        line = screen.line(y)
        end = line[last].strip('\0') or ' '
        if end not in RIGHT_EDGE or colour(line.cursor_from(last).bg) != page or any(line[x] == GUTTER for x in range(last)):
            return y
    return None


answer['edges'] = []
for bar in OWNED_BARS:
    row = ragged(bars[bar][0])
    answer['edges'].append(f'{bar} every row' if row is None else f'{bar} row {row} is ragged')
# kitty gives a bar fewer columns than the sliver only in a window as narrow
for columns in range(1, SLIVER_COLUMNS):
    row = ragged(vertical(TALL_LINES, columns)[0])
    answer['edges'].append(f'{columns} columns every row' if row is None else f'{columns} columns row {row} is ragged')
answer['counted'] = []
for bar in OWNED_BARS:
    screen = bars[bar][0]
    miscounted = PAINTED.get(id(screen), (None, None))[1]
    answer['counted'].append(f'{bar} painted no row' if miscounted is None else f'{bar} {miscounted[0]} of {screen.columns}' if miscounted else f'{bar} every row')
answer['italic'] = [
    f'{bar} blank' if not any(answer[bar]) else f'{bar} upright' if not any(answer[bar + '_italic']) else f'{bar} slanted'
    for bar in list(bars) + list(strips)
]


def every_size():
    "the card's form at every height from a row a tab to past the tall form, and a fingerprint of all that is drawn there and in a strip at every other width"
    import hashlib

    def printed(screens):
        digest = hashlib.sha256()
        for screen in screens:
            digest.update(repr(sorted(answers(screen).items())).encode())
        return digest.hexdigest()[:16]

    forms, cards = [], []
    for lines in range(len(TABS), TALLEST_LINES + 1):
        cards.append(vertical(lines, active=INNER)[0])
        layout = drawer.get('_layout')
        forms.append(f'{lines}:' + ('none' if layout is None else layout.form.name.lower() + ('' if layout.top_edge else '-bare')))
    strips, at, at_line = [], [], []
    for columns in range(NARROWEST_COLUMNS, WIDEST_COLUMNS + 1):
        for active in (FIRST, INNER):
            for new_tab in (False, True):
                strips.append(horizontal(len(TABS), columns, active=active, new_tab=new_tab)[0])
                if not new_tab and (columns, active) in STRIPS_AT:
                    drawn = answers(strips[-1])
                    at.append(f"{columns} {active} {drawn[''][0]}")
                    at_line.append(f"{columns} {active} {drawn['_line'][0]}")
    return [' '.join(forms)], [f'card {printed(cards)}'], [f'strip {printed(strips)}'], at, at_line


answer['forms'], answer['every_height'], answer['every_width'], answer['strips_at'], answer['strips_at_line'] = every_size()


answer['unreported'] = [
    f'{kind} '
    + (
        'raised ' + ' '.join(raised[unread] + raised[twin]) if raised[unread] or raised[twin]
        else 'never read' if not unreadable_read[unread]
        else 'as unreported' if any(answer[unread]) and all(answer[unread + suffix] == answer[twin + suffix] for suffix in ('', '_ink', '_bold', '_italic', '_fill', '_line', '_tabs'))
        else 'differs'
    )
    for kind, unread, twin in (('card', 'unread', 'unreported'), ('strip', 'strip_unread', 'strip_unreported'))
]
answer['drags'] = [f"dragged as plus, ending {answer['plus'][-1]}" if any(answer['dragged']) and answer['dragged'] == answer['plus'] else 'dragged differs']
answer['sides'] = [f"right as left, from {answer['tall'][0]}" if any(answer['right']) and answer['right'] == answer['tall'] and answer['right_fill'] == answer['tall_fill'] else 'right differs']
RAIL = '\u2502'


def railed(screen):
    "the rows with a rail, as ranges: `1-7 11-15`"
    rows = [y for y in range(screen.lines) if screen.line(y)[1] == RAIL]
    spans, start = [], None
    for y in rows:
        if start is None or y != last + 1:
            if start is not None:
                spans.append(f'{start}-{last}')
            start = y
        last = y
    if start is not None:
        spans.append(f'{start}-{last}')
    return ' '.join(spans)


answer['rails'] = [f'{bar} {railed(bars[bar][0])}' for bar in ('tall', 'snug')]
# the corners that round the active tab's bands, at the column its shape starts
BAND_CORNERS = ('\U0001fbee', '\U0001fbec')
answer['bands'] = [
    f"{bar} {' '.join(str(y) for y in range(screen.lines) if screen.line(y)[2] in BAND_CORNERS)}"
    for bar, (screen, extents) in bars.items() if bar in ('tall', 'tall_inner', 'snug')
]
answer['foreground'] = foreground()


def stale():
    "a redraw in which reading the bar raises, a tab opened since the good one before it: `<kind> fresh` where it is drawn as by a drawer that never drew, else `<kind> stale`"

    def unreadable(group):
        raise OSError('no process list')

    verdicts = []
    for kind, drawn in (('card', lambda count, active: vertical(TALL_LINES, count=count, active=active)), ('strip', lambda count, active: horizontal(count, active=active))):
        drawer.update(fresh())
        drawn(STRIP_TABS, FIRST)
        stood_in, drawer['_group'] = drawer['_group'], unreadable
        RAISED.clear()
        try:
            with as_kitty_wraps():
                after = answers(drawn(STRIP_TABS + 1, STRIP_TABS + 1)[0])
                read = bool(RAISED)
                drawer.update(fresh())
                first = answers(drawn(STRIP_TABS + 1, STRIP_TABS + 1)[0])
        finally:
            drawer['_group'] = stood_in
        verdicts.append(f"{kind} {'never read' if not read else 'fresh' if any(after['']) and after == first else 'stale'}")
    return verdicts


answer['stale'] = stale()


answer['reads'] = reads()
answer['reaches'] = reaches()
answer['pins'] = pins()
print(json.dumps(answer, ensure_ascii=False))
