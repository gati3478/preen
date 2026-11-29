# The tab bar's drawer (tab_bar_style custom), for either orientation.
#
# Vertical (tab_bar_edge left). The bar's ground is the terminal's
# background, and the drawer paints the bar on it as one rounded card, inset
# half a cell at each side. The card is built for the left edge: its active
# tab opens rightward, into the terminal. A bar at the right edge draws the
# same card, opening away from it. kitty's vertical bar does not scroll: a
# tab that does not fit is not drawn. So the bar has forms, each drawn for
# every tab alike, and takes the roomiest in which all tabs fit; nothing
# moves when the active tab changes. Past one row a tab, in the last form,
# kitty drops the trailing tabs for an ellipsis.
#
# A tab is one row: its index, a gutter for the bell and any program status,
# the bright line, a working program's percentage, and a dot for the account.
# The bright line is the window title, or the directory's name when the title
# is only the tab's own path: a shell at its prompt. Under a label, which
# already names the directory, such a tab shows a quiet prompt mark instead.
# The path may be whole, under `~`, or as kitty's zsh integration cuts a deep
# one: `…/` and its last names.
#
# A run of neighbouring tabs in one directory is a group, and says its
# directory once: the first tab draws a label row above itself, the name in a
# round pill of the directory's hue. A thin rail in that hue runs down the
# group's left, and an arc in the label's row hooks it into the label. A
# directory another tab splits is two groups, each with its label. Every
# inactive tab of a directory that has a label on the bar wears its index in
# that hue, so a stray, a tab in no group whose directory has a label
# elsewhere, shows the same thread without a rail. Any other tab alone in its
# directory has a plain index, no label and no rail.
#
# The active tab is the terminal's colour from its left end through the card's
# right gutter, so it runs into the terminal. In the tall form it is taller,
# by a quarter of the row above and a quarter of the row below, round at the
# left and square where it crosses the gutter. The row above is the air of
# the tab before it, which draws that band, or the tab's own: its label's
# air, or the row a first tab with no label adds. The snug form is the tall
# one without the air under labels, so there a group's first tab has a flat
# top under its label. In every other form the active tab is its one row with
# a round left end.
#
#   tall     a row and an air row for every tab and every label, and an air
#            row above a first tab with no label, for its upper band
#   snug     the same, with no air under a label
#   grouped  one row a tab and a label, air only where a group ends or begins
#   tight    one row a tab and a label
#   lines    one row a tab: no labels, no rails and no hues
#
# A form gives up one kind of air, for every tab alike, so one tab too many
# costs the bar that kind and no more.
#
# The drawer owns every row of the bar. kitty puts a blank row between tabs
# whenever every tab fits with one, and a drawer cannot draw in those. So the
# card's top edge is a row of its own, drawn by the first tab, and the last
# tab claims every row left over and ends them with the card's bottom edge;
# with no row to spare the card's bottom is square, and with a row a tab and
# none over its top is too: kitty has no ellipsis to draw then. That needs
# tab_title_max_lines at or above the bar's rows. With a lower setting the
# drawer cannot count on a second row for any tab, so the bar is the last
# form without the card's edges, and kitty spaces the tabs.
#
# While a window is dragged by its title bar, or with
# tab_bar_show_new_tab_button, kitty adds a tab of its own after the last. It
# is one row, a plus where an index goes, and the last tab leaves it that row,
# so the card's bottom is then square.
#
# kitty gives the bar under six columns only in a window that narrow, all of
# it. No index fits there before the card's gutter, so the card is bare.
#
# Horizontal (top or bottom), for a screen too narrow to give up columns.
# kitty's horizontal bar is one row, so there the card lies on its side: one
# strip of the card's colour, round at both ends, a tab its index, its marks
# and its bright line. A run's first tab has the directory's label before it
# while its title keeps room, and a tab of a run whose title is only its path
# is its index alone, with a cell of air each side while its label leaves it
# the columns. The active tab is the terminal's colour, round at both ends,
# with a cell of card between it and an end of the strip, at the left unless
# a label stands there. Inactive tabs share the columns evenly and the active
# tab has the rest; what the active tab leaves goes back to the inactive
# ones, evenly again. An inactive title is drawn at five cells or whole,
# never a shorter stub, and a tab too narrow for its marks keeps its index
# and, with a cell to spare, one glyph; a mark with no cell of its own is said
# by the index's ink.
#
# kitty asks for a strip's tab three times a redraw, each at another length:
# to measure it, to measure it again where it is wider than its share, and to
# draw it. The strip is planned whole when its first tab is first measured,
# and every answer after is that plan's, so what is measured is what is drawn.
# Where the tabs at their fewest are more than the columns, the plan is the
# leading ones that fit before kitty's ellipsis.
#
# A tab's directory is the one its shell last reported (OSC 7), which a
# program started there does not move; with no report, one that does not
# decode, or behind ssh, the oldest foreground process's. kitty's
# `launch --cwd=last_reported` reads the same report, so cmd+t opens where
# the name says. With no report, or behind ssh, the two part: kitty falls
# back to the newest foreground process's directory.
#
# A directory has a hue of its own, by a checksum of its path, so it keeps it
# across restarts and across broken runs; where a neighbouring group has that
# hue it takes the next, since two groups side by side in one hue read as
# one. tab_hues.json beside this file may pin one instead, by the last name
# in the directory's path, so home by its folder's name and never `~`:
# {"name": "#rrggbb"}.
#
# Whose Claude Code session a tab holds is read from CSHIP_ACCOUNT in the
# environment of the command the shell started there, a JSON object whose
# organization_name a launcher sets. It is a mark, gold for the personal
# account and purple for any other: a dot at the right of a vertical tab, and
# a line under a strip's index. A tab with no session has no mark, nor has a
# session whose account has no name.
#
# An index wears its directory's hue as above on the card, and in a strip
# wherever that directory has a run; otherwise it is plain, a step dimmer
# past the last one cmd+N jumps to. The active tab's is the name's ink. A
# strip's tab with no cell for its mark says it by its index's colour, under
# no account's line; the active tab says only a red one.
#
# A program's status is coloured by what it asks of you: the bell's red when
# the program is blocked or has failed, a bright cream when it is done, and
# otherwise the tab's quiet ink.
#
# The bright line is active_tab_background in bold on the active tab and
# PRIMARY elsewhere. The remaining colours are the Gruvbox constants below.
import enum
import functools
import json
import os
import re
import zlib
from bisect import bisect_right
from time import monotonic
from typing import NamedTuple

from kitty.fast_data_types import Screen, get_boss, get_options, get_window_being_dragged
from kitty.tab_bar import DrawData, ExtraData, TabAccessor, TabBarData, as_rgb
from kitty.utils import color_as_int, path_from_osc7_url

GOLD = as_rgb(0xFABD2F)
PURPLE = as_rgb(0xD3869B)
RED = as_rgb(0xFB4934)
NAME = as_rgb(0xD5C4A1)
PRIMARY = as_rgb(0xBDAE93)
# the terminal's foreground: a step above a working status's ink, which a
# glyph alone does not tell from it
DONE = as_rgb(0xEBDBB2)
# The status glyphs that take an ink of their own, as kitty 0.51.1's
# status_symbol writes them: blocked and failed, then done.
STATUS_INKS = {'': RED, '': RED, '': DONE}
# Gruvbox dark0_soft: a step above the terminal's background, which shows
# round the card and through the active tab.
CARD_SURFACE = as_rgb(0x32302F)
# The card's quiet inks: an index cmd+N jumps to, one past the last it does,
# a status that asks nothing, and a shell at its prompt under a label.
CARD_INDEX_JUMP = as_rgb(0xA89984)
CARD_INDEX_PLAIN = as_rgb(0x928374)
CARD_QUIET = as_rgb(0xA89984)
CARD_IDLE = as_rgb(0x928374)
LABEL_TEXT = as_rgb(0x1D2021)
# What a directory's checksum deals from. Orange is left out: beside it a
# blocked session's red read weaker. Neutral blue 458588 is too: no label
# text reaches 4.5:1 on it. Red, aqua, gold and purple are spent on meanings.
HUES = tuple(as_rgb(hue) for hue in (0x83A598, 0xB8BB26, 0x98971A))
HUES_FILE = 'tab_hues.json'
HUE_PATTERN = re.compile('#[0-9a-fA-F]{6}')

ACCOUNT_VARIABLE = 'CSHIP_ACCOUNT'
MACOS_PRIVATE_ROOTS = ('/tmp', '/var', '/etc')
PERSONAL_ACCOUNT = 'personal'
SSH = 'ssh'
# seconds a process's answer, whether it is ssh or whose session it holds,
# is kept, and how many answers: one is asked again, never dropped, so
# unbounded they would hold every pid a tab ever ran
ASKED_EVERY = 5
ANSWERS_KEPT = 1024
INDEX_WIDTH = 2
LAST_JUMP_INDEX = 9
# In a horizontal strip: the least of the active tab's title worth drawing,
# the most of a label, a tab's two ends, a label's caps, and the air round an
# index alone.
MIN_STRIP_TITLE = 3
MAX_STRIP_LABEL = 12
STRIP_ENDS = 2
LABEL_ENDS = 2
STRIP_AIR = 2
# An inactive tab's title is drawn at this many cells or whole, never
# shorter: two letters and an ellipsis name nothing.
STRIP_TITLE_FLOOR = 5
# what kitty's stop draws over a strip's last two columns: ' …'
KITTY_ELLIPSIS = 2
# the fewest columns a mark's cell takes: a space and a glyph
LEAST_MARK = 2
PILL_LEFT = ''
PILL_RIGHT = ''
UNDERLINE = 1
NO_DECORATION = 0

# A vertical row's columns from the left: the card's gutter, the rail, the
# left end of the active shape or of a label, the index, a gap, the marks'
# gutter, then the bright line. Marks wider than their gutter push it right.
RAIL_COLUMN = 1
SHAPE_COLUMN = RAIL_COLUMN + 1
INDEX_COLUMN = SHAPE_COLUMN + 1
MARKS_COLUMN = INDEX_COLUMN + INDEX_WIDTH + 1
MARKS_WIDTH = 2
TITLE_COLUMN = MARKS_COLUMN + MARKS_WIDTH
# a label's name follows its left end and a space
LABEL_NAME_COLUMN = SHAPE_COLUMN + 2
# And from the right edge, as distances: the card's gutter, the last full cell
# of the card and of the active shape, the account's dot, and the gap where
# the bright line stops.
GUTTER_INSET = 1
EDGE_INSET = GUTTER_INSET + 1
DOT_INSET = EDGE_INSET + 1
GAP_INSET = DOT_INSET + 1
# the fewest columns with room for an index before the gutter
LEAST_CARD = INDEX_COLUMN + INDEX_WIDTH + GUTTER_INSET

RAIL = '│'
# the arc that turns a rail into its label's left end
HOOK = '╭'
# a round dot from the font: kitty's own sextant pip is square
ACCOUNT_DOT = '•'
NEW_TAB = '+'
# what a tab under a label shows when its title is only its path
PROMPT = '❯'
# how a shell's title opens when it holds only the end of a long path
SHORTENED = '…/'
# how kitty 0.51.1's status_symbol ends a working program's progress
PERCENT = '%'
# The card's gutters: half a cell of card, the other half the terminal's.
HALF_RIGHT = '▐'
HALF_LEFT = '▌'
# Every round corner is a quarter-row band ended by one of kitty's quarter
# discs, 5 pt in radius: nothing else kitty draws itself rounds a fill taller
# than a row. A band is the row's lower quarter above a fill, its upper
# quarter below one.
BAND_ABOVE = '▂'
BAND_BELOW = '\U0001fb82'
CORNER_TOP_LEFT = '\U0001fbee'
CORNER_TOP_RIGHT = '\U0001fbed'
CORNER_BOTTOM_LEFT = '\U0001fbec'
CORNER_BOTTOM_RIGHT = '\U0001fbef'
# In the gutter beside the active tab's bands the card's edge stops a quarter
# row short, so the opening keeps the active tab's height across it: octants,
# the left half's upper three quarters and its lower three.
OPENING_ABOVE = '\U0001cd0d'
OPENING_BELOW = '\U0001cd48'


class _Form(enum.Enum):
    TALL = enum.auto()
    SNUG = enum.auto()
    GROUPED = enum.auto()
    TIGHT = enum.auto()
    LINES = enum.auto()


class _Bar(NamedTuple):
    'who is where on the bar, read once a redraw; a list holds one entry a tab, in bar order'

    directories: list[str]
    # whether each tab is behind ssh
    remote: list[bool]
    # for each tab, the first and last of the run of neighbours sharing its directory
    runs: list[tuple[int, int]]
    # the directories with a run of two tabs or more, each with its hue
    grouped: dict[str, int]


class _Layout(NamedTuple):
    'how a vertical bar lays one redraw out, the same for every tab of it; a list holds one entry a tab, in bar order'

    form: _Form
    # the rows a tab draws in, and the rows it claims: the first tab's with
    # the card's top edge, the last one's with every row left over
    heights: list[int]
    spans: list[int]
    labelled: list[bool]
    # the drawer owns every row, so the card has its edges
    owned: bool
    # the top one a row of its own, which the last form gives up when it has
    # a row a tab and none over
    top_edge: bool
    new_tab: bool


class _Cells:
    'one bar row as cells, painted in one pass: nothing wraps and nothing is left unpainted'

    def __init__(self, columns: int, ground: int) -> None:
        self.columns = columns
        self.cells = [[' ', 0, ground, False] for _ in range(columns)]

    def fill(self, start: int, stop: int, bg: int) -> None:
        for x in range(max(0, start), min(self.columns, stop)):
            self.cells[x][2] = bg

    def put(self, x: int, text: 'str | _Text', fg: int, bold: bool = False, bg: int | None = None) -> int:
        'a text from column x, each grapheme on the cells kitty draws it in'
        if isinstance(text, str):
            text = _text(text, self.columns)
        start = 0
        for grapheme, end in zip(text.graphemes, text.ends):
            width, start = end - start, end
            if x + width > self.columns:
                continue

            cell = self.cells[x]
            cell[0], cell[1], cell[3] = grapheme, fg, bold
            if bg is not None:
                cell[2] = bg

            # the cells after the first are the grapheme's too: never painted themselves
            for second in range(x + 1, x + width):
                self.cells[second][0] = ''

            x += width
        return x

    def paint(self, screen: Screen, y: int) -> None:
        screen.cursor.x, screen.cursor.y = 0, y
        screen.cursor.italic = False
        screen.cursor.decoration, screen.cursor.decoration_fg = NO_DECORATION, 0

        for ch, fg, bg, bold in self.cells:
            if not ch:
                continue
            screen.cursor.fg, screen.cursor.bg, screen.cursor.bold = fg, bg, bold
            screen.draw(ch)

        screen.cursor.bold = False


class _Card:
    "the card's rows, for a bar this wide on a terminal of this colour"

    def __init__(self, columns: int, page: int) -> None:
        self.columns, self.page = columns, page
        self.gutter = columns - GUTTER_INSET
        self.edge = columns - EDGE_INSET

    def row(self, rail: int | None = None) -> _Cells:
        'an empty row of the card, with a rail when given its hue'
        cells = _Cells(self.columns, CARD_SURFACE)
        cells.put(0, HALF_RIGHT, CARD_SURFACE, bg=self.page)
        cells.put(self.gutter, HALF_LEFT, CARD_SURFACE, bg=self.page)
        if rail is not None:
            cells.put(RAIL_COLUMN, RAIL, rail)
        return cells

    def end(self, left: str, band: str, right: str) -> _Cells:
        "the card's top or bottom edge"
        cells = _Cells(self.columns, self.page)
        cells.put(0, left, CARD_SURFACE)
        cells.put(1, band * (self.gutter - 1), CARD_SURFACE)
        cells.put(self.gutter, right, CARD_SURFACE)
        return cells

    def band(self, cells: _Cells, corner: str, band: str, opening: str) -> _Cells:
        "the active shape's quarter of an air row"
        cells.put(SHAPE_COLUMN, corner, self.page)
        cells.put(SHAPE_COLUMN + 1, band * (self.edge - SHAPE_COLUMN), self.page)
        cells.put(self.gutter, opening, CARD_SURFACE, bg=self.page)
        return cells

    def band_above(self, cells: _Cells) -> _Cells:
        return self.band(cells, CORNER_TOP_LEFT, BAND_ABOVE, OPENING_ABOVE)

    def band_below(self, cells: _Cells) -> _Cells:
        return self.band(cells, CORNER_BOTTOM_LEFT, BAND_BELOW, OPENING_BELOW)

    def open(self, cells: _Cells, left: str) -> None:
        "the active tab's own row: the terminal's colour from this left end through the gutter"
        cells.put(SHAPE_COLUMN, left, self.page)
        cells.fill(SHAPE_COLUMN + 1, self.columns, self.page)
        cells.put(self.gutter, ' ', self.page, bg=self.page)


def _pinned_hues() -> dict[str, int]:
    "a directory's name to its hue, from HUES_FILE; none when the file is absent or is not such a JSON object"
    # kitty runs this file by its path in its config directory, so beside
    # this file is there, even where this file is a link to elsewhere
    try:
        with open(os.path.join(os.path.dirname(__file__), HUES_FILE), encoding='utf-8') as file:
            pins = json.load(file)
    except (OSError, ValueError, RecursionError):
        return {}

    if not isinstance(pins, dict):
        return {}
    return {
        name: as_rgb(int(colour[1:], 16))
        for name, colour in pins.items()
        if isinstance(colour, str) and HUE_PATTERN.fullmatch(colour)
    }


# by pid: when the process was asked its command, or whose session it holds, and its answer
_commands: dict[int, tuple[float, list[str]]] = {}
_accounts: dict[int | None, tuple[float, str | None]] = {}
_pinned = _pinned_hues()
_bar: _Bar | None = None
# whether the call before measured the last tab of a strip
_strip_measured = False
_layout: _Layout | None = None
_strip: 'list[list[_Run]] | None' = None
# A control character drawn moves the cursor: kitty cleans a window's title
# of all but SUB and ESC, and a tab's set by hand of none (Window.set_title
# against Tab.set_title, 0.51.1), and a directory's name is anyone's.
CONTROLS = dict.fromkeys(range(ord(' ')))
# the most code points kitty keeps in a cell (MAX_NUM_CODEPOINTS_PER_CELL, 0.51.1)
CELL_CODE_POINTS = 24
# kitty draws a text alike every time, and a redraw draws the texts the one
# before did: how many texts' cells, and how many widths, are kept
TEXTS_KEPT, WIDTHS_KEPT = 256, 4096
# a line of kitty's own screen, on which a text is drawn to be measured
RULER = Screen(None, 1, 1, 0)


def _ruler(cells: int) -> Screen:
    "the ruler with a space drawn, as before every text in the bar, and room for cells more"
    if RULER.columns < 1 + cells:
        RULER.resize(1, 1 + cells)
    RULER.cursor.x = 0
    RULER.draw(' ')
    return RULER


@functools.lru_cache(maxsize=WIDTHS_KEPT)
def _cells(text: str) -> int:
    "the cells kitty takes to draw the text where the bar draws it, after a space or a cell like one"
    # no code point takes more than two
    ruler = _ruler(2 * len(text))
    ruler.draw(text)
    return ruler.cursor.x - 1


class _Text(NamedTuple):
    "a text as far as a bar can show it: its graphemes, each with the cells to its end"

    graphemes: list[str]
    ends: list[int]
    cells: int

    def shown(self, width: int) -> '_Text':
        'it cut to width cells, the last an ellipsis when cut'
        if self.cells <= width:
            return self
        if width <= 0:
            return _Text([], [], 0)
        kept = bisect_right(self.ends, width - 1)
        end = self.ends[kept - 1] if kept else 0
        return _Text(self.graphemes[:kept] + ['…'], self.ends[:kept] + [end + 1], end + 1)

    def cut(self, width: int) -> str:
        return ''.join(self.shown(width).graphemes)


@functools.lru_cache(maxsize=TEXTS_KEPT)
def _text(text: str, columns: int) -> _Text:
    "the graphemes of a text as the bar draws it, what kitty puts in each cell, with the columns to its end, as far as one past columns, which a bar of that many never shows: a title can be any length"
    # Drawn on kitty's own screen as the bar draws it, a call a cell after a
    # space, so each cell is as kitty makes it there: a skin tone, a
    # variation selector or a Thai vowel can widen the cell before. A code
    # point that begins no cell is drawn in the call of the cell before, as
    # far as kitty keeps code points in a cell, and so is one after a cell
    # that would join any after it (a prepended mark, ൎ). Before the first
    # cell that cell is the drawer's, and a last cell that would join the
    # next would join the drawer's, so neither is drawn. Past columns, room
    # for a cell of two columns and a space.
    ruler = _ruler(columns + 3)
    graphemes: list[str] = []
    ends: list[int] = []
    # code points not drawn since the cells last changed: drawn again, they would not be again
    refused: set[str] = set()
    for point in text.translate(CONTROLS):
        if ends and ends[-1] > columns:
            break
        if point in refused:
            continue
        before = ruler.cursor.x
        ruler.draw(point)
        if ruler.cursor.x > before and ruler.line(0).width(before):
            ruler.cursor.x = before
            ruler.draw(' ')
            if ruler.cursor.x > before:
                ruler.cursor.x = before
                ruler.draw(point)
                graphemes.append(point)
                ends.append(ruler.cursor.x - 1)
                refused.clear()
                continue
        elif not graphemes:
            ruler = _ruler(columns + 3)
            refused.add(point)
            continue
        if len(graphemes[-1]) < CELL_CODE_POINTS:
            graphemes[-1] += point
            refused.clear()
        else:
            refused.add(point)
        ruler.cursor.x = 1 + (ends[-2] if len(ends) > 1 else 0)
        ruler.draw(graphemes[-1])
        ends[-1] = ruler.cursor.x - 1
    if ends and ends[-1] <= columns:
        ruler.draw(' ')
        if ruler.cursor.x - 1 == ends[-1]:
            del graphemes[-1], ends[-1]
    return _Text(graphemes, ends, ends[-1] if ends else 0)


def _cut(text: str, width: int) -> str:
    'what of the text is shown, cut to width cells, with an ellipsis when cut'
    return _text(text, width).cut(width)


def _name_of(directory: str, fallback: str) -> str:
    if directory == os.path.expanduser('~'):
        return '~'
    return os.path.basename(directory.rstrip('/')) or directory or fallback


def _group(group: int) -> list[int]:
    "the pids of a foreground group, from the process list kitty keeps through a redraw"
    from kitty.child import processes_in_group

    return processes_in_group(group)


def _remote(window) -> bool:
    "whether the window is behind ssh, told as kitty's child_is_remote tells it: a foreground process whose command is named ssh"
    # child_is_remote also resolves every foreground process's directory and
    # reads none of them, and asking it was 87% of a redraw on a live bar
    # (27-11-2026, 14 tabs, ten processes a tab). So a process is asked its
    # command alone, and that answer is kept.
    group = _foreground(window)
    if group is None:
        return False
    remote = False
    for pid in _group(group):
        command = _kept(_commands, pid, window.child.cmdline_of_pid)
        remote = remote or (bool(command) and os.path.basename(command[0]).lower() == SSH)
    return remote


def _kept(answers: dict, pid: int | None, ask):
    "the process's answer to ask, kept in answers and asked again only by a redraw ASKED_EVERY seconds on: a process that execs keeps its pid"
    if len(answers) > ANSWERS_KEPT:
        answers.clear()
    now = monotonic()
    asked, answer = answers.get(pid, (None, None))
    if asked is None or now - asked >= ASKED_EVERY:
        answer = ask(pid)
        answers[pid] = now, answer
    return answer


def _directory(window, remote: bool | None = None) -> str:
    "what the shell last reported, as kitty's --cwd=last_reported reads it, else the oldest foreground process's directory"
    if window is None:
        return ''
    reported = window.screen.last_reported_cwd
    if reported and not (_remote(window) if remote is None else remote):
        # kitty keeps the bytes the shell sent, so a report may hold a byte no
        # UTF-8 decodes, or a URL urlparse refuses: that is no report
        try:
            path = path_from_osc7_url(reported)
        except ValueError:
            path = ''
        if path:
            return path
    return window.get_cwd_of_child(oldest=True) or ''


def _tab_window(tab: TabBarData):
    boss = get_boss()
    kitty_tab = boss.tab_for_id(tab.tab_id) if boss else None
    return kitty_tab.active_window if kitty_tab else None


def _unaliased(path: str) -> str:
    # A process's directory is read resolved and a shell's title is not:
    # /private/tmp against /tmp. Told from the text alone: any program can
    # set a title, and a path from one is never looked up on disk.
    for root in MACOS_PRIVATE_ROOTS:
        if path == '/private' + root or path.startswith('/private' + root + '/'):
            return path[len('/private') :]
    return path


def _title(tab: TabBarData, directory: str, remote: bool) -> str:
    "the tab's title, or nothing when it is only what the tab's name already says"
    title = tab.title
    if not directory:
        # no directory to name the tab by, so the title is its name
        return ''
    if remote:
        # a path in the title is the far side's; the name is this side's
        return title
    try:
        said = os.path.expanduser(title)
    except ValueError:
        # a NUL in the name after `~`, as a title set by hand can hold: no one's home
        said = title
    here, said = _unaliased(directory.rstrip('/')), _unaliased(said.rstrip('/'))
    if said.startswith(SHORTENED):
        # the end of the path, from the start of one of its names
        end = said[len(SHORTENED) :]
        return '' if here.endswith('/' + end) else title
    return '' if said == here else title


def _status_ink(status: str) -> int | None:
    return next((ink for glyph, ink in STATUS_INKS.items() if glyph in status), None)


def _foreground(window) -> int | None:
    # The foreground group's leader is the command the shell started, and its
    # pid is the group's id. By pid order a session's helper can come first
    # once pids wrap, and a helper need not carry the variable.
    try:
        return os.tcgetpgrp(window.child.child_fd)
    except Exception:
        return None


def _account_of(pid: int | None) -> str | None:
    "whose session a command holds: the organization_name the process pid was started with; None with no session, or no name"
    from kitty.child import environ_of_process

    try:
        name = json.loads(environ_of_process(pid).get(ACCOUNT_VARIABLE)).get('organization_name')
    except Exception:
        return None
    return name if isinstance(name, str) and name else None


def _account_color(window) -> int | None:
    "gold for the personal account's session, purple for any other's, None with no session"
    account = _kept(_accounts, _foreground(window), _account_of)
    if account is None:
        return None
    return GOLD if account == PERSONAL_ACCOUNT else PURPLE


def _manager(tab: TabBarData):
    boss = get_boss()
    return boss.os_window_map.get(tab.os_window_id) if boss else None


def _tabs(tab: TabBarData) -> list:
    "kitty's tabs, in bar order"
    manager = _manager(tab)
    # the tabs kitty draws, which tab_bar_filter can make fewer than the manager's
    shown = getattr(manager, 'tabs_to_be_shown_in_tab_bar', None) if manager else None
    return list(manager.tabs if shown is None else shown) if manager else []


def _windows(tab: TabBarData) -> list:
    "every tab's active window, in bar order"
    return [t.active_window for t in _tabs(tab)]


def _runs(directories: list[str]) -> list[tuple[int, int]]:
    'for each position, the first and last of the run of neighbours sharing its directory; a tab with none is a run alone'
    runs: list[tuple[int, int]] = []
    first = 0
    for at in range(1, len(directories) + 1):
        if at == len(directories) or directories[at] != directories[first] or not directories[first]:
            runs += [(first, at - 1)] * (at - first)
            first = at
    return runs


def _deal(groups: list[str]) -> dict[str, int]:
    "a hue for each directory of the bar's groups, given in bar order: a pin, else its checksum's, else the next one no neighbouring group has"
    beside: dict[str, set[str]] = {directory: set() for directory in groups}
    for one, other in zip(groups, groups[1:]):
        beside[one].add(other)
        beside[other].add(one)

    hues = {directory: _pinned[name] for directory in beside if (name := os.path.basename(directory.rstrip('/'))) in _pinned}
    for directory in beside:
        if directory in hues:
            continue
        taken = {hues[neighbour] for neighbour in beside[directory] if neighbour in hues}
        # the name's bytes on disk: one no UTF-8 decodes is read with lone surrogates
        own = zlib.crc32(os.fsencode(directory)) % len(HUES)
        turn = HUES[own:] + HUES[:own]
        # with every hue taken beside it, its own
        hues[directory] = next((hue for hue in turn if hue not in taken), turn[0])
    return hues


def _new_tab_follows() -> bool:
    "whether kitty draws a tab of its own after the last, by TabManager.tab_bar_data's own test"
    return bool(get_options().tab_bar_show_new_tab_button or get_window_being_dragged()[1])


def _make_bar(tab: TabBarData) -> _Bar:
    windows = _windows(tab)
    remote = [_remote(window) for window in windows]
    directories = [_directory(window, behind_ssh) for window, behind_ssh in zip(windows, remote)]
    runs = _runs(directories)
    groups = [directories[first] for at, (first, last) in enumerate(runs) if at == first and last > first]
    return _Bar(directories, remote, runs, _deal(groups))


def _make_layout(bar: _Bar, screen: Screen) -> _Layout:
    count, runs = len(bar.directories), bar.runs
    owned = get_options().tab_title_max_lines >= screen.lines
    new_tab = _new_tab_follows()
    labelled = [first == at and last > first for at, (first, last) in enumerate(runs)]
    lone = [first == last for first, last in runs]
    # where a run ends and the next begins, unless both are tabs alone
    breaks = [last == at and at + 1 < count and not (lone[at] and lone[at + 1]) for at, (first, last) in enumerate(runs)]
    heights = {
        # a first tab with no label has an air row above it, for its upper band
        _Form.TALL: [2 + 2 * labelled[at] + (at == 0 and not labelled[at]) for at in range(count)],
        _Form.SNUG: [2 + labelled[at] + (at == 0 and not labelled[at]) for at in range(count)],
        _Form.GROUPED: [1 + labelled[at] + breaks[at] for at in range(count)],
        _Form.TIGHT: [1 + labelled[at] for at in range(count)],
        _Form.LINES: [1] * count,
    }
    # the card's top edge and kitty's own tab are a row each
    room = screen.lines - owned - new_tab

    # without every row the drawer cannot count on a second one for any tab
    forms = (_Form.TALL, _Form.SNUG, _Form.GROUPED, _Form.TIGHT) if owned else ()
    form = next((candidate for candidate in forms if sum(heights[candidate]) <= room), _Form.LINES)

    if form is _Form.LINES:
        labelled = [False] * count

    top_edge = owned and sum(heights[form]) <= room
    spans = list(heights[form])
    if owned and count:
        spans[0] += top_edge
        # the last tab takes the rows left over, so kitty has none to space tabs with
        spans[-1] = max(spans[-1], screen.lines - new_tab - sum(spans[:-1]))

    return _Layout(form, heights[form], spans, labelled, owned, top_edge, new_tab)


def _bar_for(tab: TabBarData, index: int, measuring: bool, strip_last: bool = False) -> _Bar:
    "this redraw's bar: read when its first tab is measured, so every tab's directory is read once a redraw"
    global _bar, _strip_measured, _layout, _strip
    # kitty measures every tab a redraw and then draws them, tab 1 first each
    # time (update_vertical, update_horizontal). The bar is read at tab 1 of
    # the measuring pass and kept through the drawing pass that follows, so
    # both agree on every height; the next redraw starts at tab 1 again, so a
    # tab opened, closed or moved to another directory never meets an older
    # bar. In a strip kitty measures again each tab wider than its share,
    # straight after measuring the last: tab 1 met there is the same redraw's.
    # A reading that raises leaves no bar, so kitty draws that tab faded and
    # the next call reads again, never drawing from an older bar.
    if _bar is None or (index == 1 and measuring and not _strip_measured):
        _bar = _layout = _strip = None
        _bar = _make_bar(tab)
    _strip_measured = measuring and strip_last
    return _bar


def _layout_for(bar: _Bar, screen: Screen) -> _Layout:
    "a vertical bar's layout, made once for each reading of the bar"
    global _layout
    if _layout is None:
        _layout = _make_layout(bar, screen)
    return _layout


def _program_status(tab: TabBarData) -> str:
    return TabAccessor(tab.tab_id).program_status if get_boss() else ''


def _bright(tab: TabBarData, directory: str, remote: bool, named: bool, columns: int) -> _Text:
    "the bright line, as far as a bar columns wide shows it: the title; where it says nothing more, the directory's name, or nothing when a label already names it"
    title = _text(_title(tab, directory, remote), columns)
    return title if title.cells or named else _text(_name_of(directory, tab.title), columns)


def _marks(draw_data: DrawData, tab: TabBarData) -> tuple[str, str, str, int]:
    "the bell; the status glyph, with a count when several windows share the status; a working program's percentage; the status's ink"
    bell = draw_data.bell_on_tab.strip() if tab.needs_attention else ''
    words = _program_status(tab).split()
    progress = words.pop() if words and words[-1].endswith(PERCENT) else ''
    status = ' '.join(words)
    return bell, status, progress, _status_ink(status) or CARD_QUIET


def _finish(screen: Screen, first_row: int, rows: int) -> int:
    screen.cursor.bg = 0
    screen.cursor.y = first_row + rows - 1
    return screen.cursor.x


def draw_tab(
    draw_data: DrawData, screen: Screen, tab: TabBarData, before: int, max_tab_length: int, index: int, is_last: bool, extra_data: ExtraData
) -> int:
    # a bar at the right edge is the left one's card, unmirrored
    if draw_data.tab_bar_edge in ('left', 'right'):
        return _draw_vertical(draw_data, screen, tab, index, extra_data)
    return _draw_horizontal(draw_data, screen, tab, index, is_last, extra_data)


def _label_row(card: _Card, name: str, hue: int) -> _Cells:
    label = card.row()
    gap = card.columns - GAP_INSET
    # the pill's right end may stand in the gap, its name a space short of it;
    # a card too narrow for that loses the pill's end and keeps its own
    label.put(SHAPE_COLUMN, PILL_LEFT, hue)
    x = label.put(SHAPE_COLUMN + 1, ' ' + _cut(name, gap - 1 - LABEL_NAME_COLUMN) + ' ', LABEL_TEXT, bold=True, bg=hue)
    if x < card.gutter:
        label.put(x, PILL_RIGHT, hue)
    label.put(RAIL_COLUMN, HOOK, hue)
    return label


def _index_ink(index: int, thread: int | None) -> int:
    "its directory's hue, else plain, a step dimmer past the last index cmd+N jumps to"
    if thread is not None:
        return thread
    return CARD_INDEX_JUMP if index <= LAST_JUMP_INDEX else CARD_INDEX_PLAIN


def _tab_row(
    card: _Card, draw_data: DrawData, tab: TabBarData, index: int, bright: _Text, rail: int | None, thread: int | None, tall: bool, named: bool
) -> _Cells:
    window = _tab_window(tab)
    account = _account_color(window)
    bell, status, progress, status_ink = _marks(draw_data, tab)
    line = card.row(rail)
    if tab.is_active:
        card.open(line, HALF_RIGHT if tall else PILL_LEFT)

    line.put(INDEX_COLUMN, f'{index:>{INDEX_WIDTH}}', NAME if tab.is_active else _index_ink(index, thread), bold=tab.is_active)

    # everything stops at the gap: a bar too narrow loses text, never the card's edge
    gap = card.columns - GAP_INSET
    x = MARKS_COLUMN
    if bell:
        x = line.put(x, _cut(bell, gap - x), RED) + 1
    if status:
        x = line.put(x, _cut(status, gap - x), status_ink) + 1
    x = max(x, TITLE_COLUMN)

    # a percentage stands at the right, where it moves no title, and gives way when the marks leave it no room
    end = gap
    shown = _text(progress, gap)
    if shown.cells and gap - shown.cells >= x:
        end = gap - shown.cells - 1
        line.put(end + 1, shown, status_ink)

    idle = named and not bright.cells
    accent = as_rgb(color_as_int(draw_data.active_bg))
    ink = accent if tab.is_active else CARD_IDLE if idle else PRIMARY
    line.put(x, _cut(PROMPT, end - x) if idle else bright.shown(end - x), ink, bold=tab.is_active)
    # the dot gives way before the index does
    if account is not None and card.columns - DOT_INSET >= MARKS_COLUMN:
        line.put(card.columns - DOT_INSET, ACCOUNT_DOT, account)
    return line


def _tab_rows(
    card: _Card, bar: _Bar, layout: _Layout, draw_data: DrawData, tab: TabBarData, index: int, extra_data: ExtraData
) -> list[_Cells]:
    'the rows a tab draws in: its label and air, its own row, the air beneath'
    at = index - 1
    directory = bar.directories[at]
    # only a directory with a group shows a hue
    hue = bar.grouped.get(directory, HUES[0])
    first, last = bar.runs[at]
    labelled = layout.labelled[at]
    tall = layout.form in (_Form.TALL, _Form.SNUG)
    shaped = tall and tab.is_active
    rows: list[_Cells] = []

    def air_above(rail: int | None) -> _Cells:
        return card.band_above(card.row(rail)) if shaped else card.row(rail)

    if tall and at == 0 and not labelled:
        rows.append(air_above(None))

    if labelled:
        rows.append(_label_row(card, _name_of(directory, tab.title), hue))
        if layout.form is _Form.TALL:
            # the label's own air: the rail starts in it
            rows.append(air_above(hue))

    thread = None if layout.form is _Form.LINES else bar.grouped.get(directory)
    # a tab under a label: its run has one, which the last form does not
    named = last > first and layout.labelled[first]
    bright = _bright(tab, directory, bar.remote[at], named, card.columns)
    rows.append(_tab_row(card, draw_data, tab, index, bright, thread if last > first else None, thread, tall, named))

    if layout.heights[at] > 1 + labelled:
        # a group's rail runs on through the air between its tabs
        air = card.row(hue if at < last else None)
        below = extra_data.next_tab
        # A tab under a label has no band in this row: in the tall form its
        # upper band is in the label's air, in the snug one it has none. And
        # kitty's own tab has no band.
        next_bare = at + 1 < len(bar.directories) and not layout.labelled[at + 1]
        if shaped:
            card.band_below(air)
        elif tall and next_bare and below is not None and below.is_active:
            card.band_above(air)
        rows.append(air)

    return rows


def _draw_vertical(draw_data: DrawData, screen: Screen, tab: TabBarData, index: int, extra_data: ExtraData) -> int:
    first_row = screen.cursor.y
    bar = _bar_for(tab, index, extra_data.for_layout)
    layout = _layout_for(bar, screen)
    at, count = index - 1, len(bar.directories)
    # past the last tab is kitty's own, one row
    span = layout.spans[at] if at < count else 1
    height = min(max(1, draw_data.max_tab_title_lines), span)
    if extra_data.for_layout:
        return _finish(screen, first_row, height)

    card = _Card(screen.columns, as_rgb(color_as_int(get_options().background)))
    if screen.columns < LEAST_CARD:
        rows = []
    elif at >= count:
        rows = [card.row()]
        rows[0].put(INDEX_COLUMN, f'{NEW_TAB:>{INDEX_WIDTH}}', CARD_INDEX_PLAIN)
    else:
        rows = _tab_rows(card, bar, layout, draw_data, tab, index, extra_data)
    if layout.top_edge and at == 0:
        rows.insert(0, card.end(CORNER_TOP_LEFT, BAND_ABOVE, CORNER_TOP_RIGHT))

    if height > len(rows):
        rows += [card.row() for _ in range(height - len(rows))]
        if layout.owned and at == count - 1 and not layout.new_tab:
            rows[-1] = card.end(CORNER_BOTTOM_LEFT, BAND_BELOW, CORNER_BOTTOM_RIGHT)

    for offset, cells in enumerate(rows[:height]):
        cells.paint(screen, first_row + offset)
    return _finish(screen, first_row, height)


class _Fit(NamedTuple):
    "what a strip's tab draws beside its index, cut to its columns"

    label: str
    bell: str
    status: str
    title: str
    index_ink: int
    account: int | None


class _Need(NamedTuple):
    "what a strip's tab would draw with every column it asks for"

    index: int
    active: bool
    # the strip's first tab and its last, which carry the strip's round ends
    first: bool
    last: bool
    label: str
    hue: int
    index_ink: int
    account: int | None
    bell: str
    status: str
    status_ink: int
    bright: _Text


class _Run(NamedTuple):
    "a stretch of a strip's cells in one ink on one ground; a tab is a list of them, so its width and its drawing are one thing"

    text: str
    fg: int
    bg: int = CARD_SURFACE
    bold: bool = False
    # the colour of a line under it: an account's mark
    line: int | None = None


def _span(runs: list[_Run]) -> int:
    return _cells(''.join([run.text for run in runs]))


def _fit_strip(room: int, need: _Need, label: str) -> _Fit:
    'the room columns beside the index: every mark, a title of its floor or whole, and the label while the title keeps that; short of every mark one glyph, and short of that the index in the mark\'s ink'
    marks = _cells(need.bell) + _cells(need.status)
    if room >= marks:
        floor = min(MIN_STRIP_TITLE if need.active else STRIP_TITLE_FLOOR, need.bright.cells)
        if label:
            beside = room - _cells(label) - LABEL_ENDS
            # the title stands a space after the index and the marks
            title = need.bright.cut(beside - 1 - marks)
            if beside >= marks and _cells(title) >= floor:
                return _Fit(label, need.bell, need.status, title, need.index_ink, need.account)
        title = need.bright.cut(room - 1 - marks)
        return _Fit('', need.bell, need.status, title if _cells(title) >= floor else '', need.index_ink, need.account)

    # one glyph: the bell's, else the status's without its count or percentage
    bell, status = (need.bell.strip(), '') if need.bell else ('', ''.join(need.status.split()[:1]))
    ink = _status_ink(need.status)
    if room < 1 + _cells(bell + status):
        bell, status, ink = '', '', RED if need.bell else ink
    elif not need.bell:
        ink = None
    # a mark with no cell of its own, a status beside the bell's included, is
    # said by the index's ink in place of the account's line
    return _Fit('', bell, status, '', need.index_ink if ink is None else ink, need.account if ink is None else None)


def _strip_tab(need: _Need, length: int, page: int, accent: int) -> tuple[list[_Run], bool]:
    "a strip's tab in length columns, or in the fewest it can be drawn in; and whether a mark of it has a cell"
    left_end, right_end = (PILL_LEFT if need.first else ''), (PILL_RIGHT if need.last else '')
    index_text = str(need.index)
    # An active tab at an end of the strip keeps a cell of card between its
    # round end and the strip's: always at the right, and at the left unless
    # a label stands between the two.
    pad_right = need.active and need.last
    # beside the tab's two ends and its index: the label, the marks and the bright line
    room = length - len(index_text) - STRIP_ENDS - len(left_end) - len(right_end) - pad_right
    fit = _fit_strip(room, need, need.label)
    pad_left = need.active and need.first and not fit.label
    if pad_left:
        fit = _fit_strip(room - 1, need, '')
    # A tab that is its index alone has a cell of air each side, from the
    # columns its label and its pad leave: the label is kept before the air.
    used = pad_left + (_cells(fit.label) + LABEL_ENDS if fit.label else 0)
    air = not (need.bright.cells or need.bell or need.status) and room - used >= STRIP_AIR
    bell, status = fit.bell, fit.status
    if not fit.title:
        # with no title after them the last mark keeps no space of its own
        bell, status = (bell, status.rstrip()) if status else (bell.rstrip(), status)

    runs = [_Run(left_end, CARD_SURFACE, page)]
    if fit.label:
        runs += [_Run(PILL_LEFT, need.hue), _Run(fit.label, LABEL_TEXT, need.hue, True), _Run(PILL_RIGHT, need.hue)]

    # the active tab is the terminal's colour, round at both ends
    ground = page if need.active else CARD_SURFACE
    if pad_left:
        runs.append(_Run(' ', 0))
    runs.append(_Run(PILL_LEFT if need.active else ' ', page))
    if air:
        runs.append(_Run(' ', 0, ground))
    runs.append(_Run(index_text, NAME if need.active and fit.index_ink != RED else fit.index_ink, ground, need.active, fit.account))
    if fit.title or bell or status:
        runs += [
            _Run(' ', 0, ground),
            _Run(bell, RED, ground),
            _Run(status, need.status_ink, ground),
            _Run(fit.title, accent if need.active else PRIMARY, ground, need.active),
        ]
    if air:
        runs.append(_Run(' ', 0, ground))
    runs.append(_Run(PILL_RIGHT if need.active else ' ', page))
    if pad_right:
        runs.append(_Run(' ', 0))
    runs.append(_Run(right_end, CARD_SURFACE, page))
    return [run for run in runs if run.text], bool(fit.bell or fit.status)


def _strip_needs(bar: _Bar, tab: TabBarData, draw_data: DrawData, columns: int) -> tuple[list[_Need], bool]:
    "every tab of the strip as kitty hands it over (TabManager.tab_bar_data, tabs.py at 0.51.1), and whether kitty adds its own after them"
    # a dragged window marks the tab it is over active too, which only what kitty hands over says
    handed, count = _manager(tab).tab_bar_data, len(bar.directories)
    glyph = draw_data.bell_on_tab.strip()
    needs = []
    for at, (data, directory, window) in enumerate(zip(handed, bar.directories, _windows(tab))):
        first, last = bar.runs[at]
        # only a directory with a group shows a hue
        hue = bar.grouped.get(directory, HUES[0])
        status = _program_status(data).strip()
        title = _text(_title(data, directory, bar.remote[at]), columns)
        needs.append(
            _Need(
                index=at + 1,
                active=data.is_active,
                first=at == 0,
                last=at == count - 1 and len(handed) == count,
                label=_cut(_name_of(directory, data.title), MAX_STRIP_LABEL) if first == at and last > first else '',
                hue=hue,
                index_ink=_index_ink(at + 1, bar.grouped.get(directory)),
                account=_account_color(window),
                # a mark is its glyph and one space, as on the card
                bell=glyph + ' ' if glyph and data.needs_attention else '',
                status=status + ' ' if status else '',
                status_ink=_status_ink(status) or CARD_QUIET,
                # in a run the label and the index's hue name the directory
                bright=title if title.cells or last > first else _text(_name_of(directory, data.title), columns),
            )
        )
    return needs, len(handed) > count


def _make_strip(bar: _Bar, tab: TabBarData, draw_data: DrawData, columns: int) -> list[list[_Run]]:
    "the strip, a list of runs a tab in kitty's order, kitty's own tab last where it adds one"
    # One pass over the columns kitty's own tab leaves, each step only
    # lengthening a tab: an even share for every tab and the rest for the
    # active one, the inactive ones lengthened alike while all fit, then what
    # is left to a mark with no cell and then to titles, leftmost first, each
    # as far as it goes. So:
    #   1. what kitty draws takes the room at most
    #   2. no column is given and taken back, and none is left idle while a
    #      tab has a step it could take with it
    #   3. a tab is active as kitty hands it over
    #   4. kitty measures and draws one list of runs a tab
    page, accent = as_rgb(color_as_int(draw_data.default_bg)), as_rgb(color_as_int(draw_data.active_bg))
    needs, plus = _strip_needs(bar, tab, draw_data, columns)
    # kitty's own tab, after the last, ends the strip
    own = [[_Run(f' {NEW_TAB} ', CARD_INDEX_PLAIN), _Run(PILL_RIGHT, CARD_SURFACE, page)]] if plus else []
    room, count = columns - sum(map(_span, own)), len(needs)
    drawn: dict[tuple[int, int], tuple[list[_Run], int, bool]] = {}

    def made(at: int, length: int) -> tuple[list[_Run], int, bool]:
        "the tab at that length, its width, and whether a mark it has has a cell: drawn once however often the hand-out asks"
        if (at, length) not in drawn:
            runs, marked = _strip_tab(needs[at], length, page, accent)
            drawn[at, length] = runs, _span(runs), marked or not (needs[at].bell or needs[at].status)
        return drawn[at, length]

    def width(at: int, length: int) -> int:
        return made(at, length)[1]

    def strip(lengths: list[int]) -> list[list[_Run]]:
        return [made(at, length)[0] for at, length in enumerate(lengths)] + own

    share = max(1, room // count - 1)
    if sum(width(at, share) for at in range(count)) > room and sum(width(at, 0) for at in range(count)) > room:
        return _overflowed(strip([0] * count), columns, page)
    if sum(width(at, columns) for at in range(count)) <= room:
        return strip([columns] * count)

    def first(low: int, high: int, wanted) -> int:
        "the first length after low, up to high, that is wanted, where every longer one is too"
        while high - low > 1:
            middle = (low + high) // 2
            low, high = (low, middle) if wanted(middle) else (middle, high)
        return high

    # kitty widens the last tab it hands over active, a dragged window's target among them
    active = max((at for at in range(count) if needs[at].active), default=None)
    inactive = [at for at in range(count) if at != active]
    lengths = [share] * count
    if active is not None:
        lengths[active] = max(share, room - sum(width(at, share) for at in inactive))
        if width(active, lengths[active]) + sum(width(at, share) for at in inactive) > room:
            # never more than leaves the others their fewest
            lengths[active] = room - sum(width(at, 0) for at in inactive)
    fixed = width(active, lengths[active]) if active is not None else 0
    # the longest even length at which the inactive tabs still fit: a tab is never narrower at a longer one
    low = share if fixed + sum(width(at, share) for at in inactive) <= room else -1
    # a tab is whole at the length of its whole width
    fits = first(low, max([low, *(width(at, columns) for at in inactive)]) + 1, lambda length: fixed + sum(width(at, length) for at in inactive) > room) - 1
    for at in inactive:
        lengths[at] = fits
    spare = room - sum(width(at, length) for at, length in enumerate(lengths))
    # what is left: to a mark with no cell, which says more than a title, then to the first titles it fits
    for at in (at for at in inactive if spare >= LEAST_MARK and not made(at, lengths[at])[2]):
        cell = first(lengths[at], width(at, columns), lambda length: made(at, length)[2])
        if width(at, cell) - width(at, lengths[at]) <= spare:
            spare -= width(at, cell) - width(at, lengths[at])
            lengths[at] = cell
    for at in (at for at in inactive if spare and width(at, lengths[at]) < width(at, columns)):
        widest = first(lengths[at], width(at, columns) + 1, lambda length: width(at, length) - width(at, lengths[at]) > spare) - 1
        spare -= width(at, widest) - width(at, lengths[at])
        lengths[at] = widest
    return strip(lengths)


def _overflowed(strip: list[list[_Run]], columns: int, page: int) -> list[list[_Run]]:
    "a strip of tabs at their fewest that do not fit: the leading ones that do before kitty's ellipsis, the last of them blank to the bar's end"
    # kitty draws a tab and stops, its ellipsis over the bar's last two
    # columns, where the next one's length does not fit after it
    # (update_horizontal): after the bar's end no length does. A strip a
    # column wider shows as many tabs or more, still at their fewest.
    shown, used = 1, _span(strip[0])
    while shown < len(strip) and used + _span(strip[shown]) <= columns - KITTY_ELLIPSIS:
        used, shown = used + _span(strip[shown]), shown + 1
    strip[shown - 1] = strip[shown - 1] + [_Run(' ' * (columns - used), 0, page)]
    return strip


def _strip_for(bar: _Bar, tab: TabBarData, draw_data: DrawData, screen: Screen) -> list[list[_Run]]:
    "a strip's plan, made once for each reading of the bar"
    global _strip
    if _strip is None:
        _strip = _make_strip(bar, tab, draw_data, screen.columns)
    return _strip


def _draw_horizontal(draw_data: DrawData, screen: Screen, tab: TabBarData, index: int, is_last: bool, extra_data: ExtraData) -> int:
    bar = _bar_for(tab, index, extra_data.for_layout, is_last)
    runs = _strip_for(bar, tab, draw_data, screen)[index - 1]

    screen.cursor.italic = False
    for run in runs:
        screen.cursor.fg, screen.cursor.bg, screen.cursor.bold = run.fg, run.bg, run.bold
        screen.cursor.decoration, screen.cursor.decoration_fg = (NO_DECORATION, 0) if run.line is None else (UNDERLINE, run.line)
        screen.draw(run.text)
    return screen.cursor.x


# end of tab_bar.py: install.sh refuses a copy whose last line is not this one
