"""Draw the graph of links between the notes of the vault, in the style of Obsidian's graph view.

Each note is a node, and each link from one note to another (Markdown link or
[[wikilink]]) is an edge.
Nodes are coloured by area (top-level folder) and sized by number of links.

Usage: python .github/scripts/generate_graph.py [output.svg]
"""
import math
import os
import re
import sys
from urllib.parse import unquote

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.lines import Line2D

VAULT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUTPUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(VAULT, "Pictures", "vault-graph.svg")

SKIP_DIRS = {".git", ".github", ".obsidian"}
SKIP_FILES = {"To-add.md"}  # private, not in the repository

AREAS = {  # folder -> (legend label, colour)
    "Linear algebra": ("Linear algebra", "#ff9e64"),
    "Classical Machine Learning": ("Classical ML", "#7aa2f7"),
    "Optimization": ("Optimization", "#e0af68"),
    "Reinforcement Learning": ("Reinforcement Learning", "#9ece6a"),
    "Probability and statistics": ("Probability & Statistics", "#f7768e"),
    "Coding": ("Coding", "#bb9af7"),
    "C++": ("C++", "#7dcfff"),
}
OTHER = ("Other", "#a9b1d6")
BACKGROUND = "#1e1e2e"
EDGE_COLOUR = "#565f89"
LABEL_COLOUR = "#c0caf5"

LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
WIKILINK = re.compile(r"(?<!!)\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
FENCE = re.compile(r"^\s*(```|~~~)")


def list_notes():
    notes = []
    for root, dirs, files in os.walk(VAULT):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for f in sorted(files):
            if f.endswith(".md") and f not in SKIP_FILES:
                notes.append(os.path.relpath(os.path.join(root, f), VAULT).replace("\\", "/"))
    return notes


def resolve_wikilink(name, notes):
    """Vault path of the note a [[wikilink]] points to, as Obsidian resolves it.

    `[[Note]]` matches a note by file name anywhere in the vault; `[[folder/Note]]`
    matches by the end of its path. If several notes match, the shortest path wins.
    """
    name = name.strip()
    if not name.endswith(".md"):
        name += ".md"
    matches = [n for n in notes if n == name or n.endswith("/" + name)]
    return min(matches, key=len) if matches else None


def links_of(note, notes):
    """Vault paths of the notes that `note` links to (code blocks are ignored).

    Both Markdown links and Obsidian [[wikilinks]] count.
    """
    targets, in_fence = [], False
    with open(os.path.join(VAULT, note), encoding="utf-8") as fh:
        for line in fh:
            if FENCE.match(line):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for url in LINK.findall(line):
                if url.startswith(("http:", "https:", "mailto:", "#")):
                    continue
                path = unquote(url.split("#")[0])
                if not path.endswith(".md"):
                    continue
                full = os.path.normpath(os.path.join(VAULT, os.path.dirname(note), path))
                targets.append(os.path.relpath(full, VAULT).replace("\\", "/"))
            for name in WIKILINK.findall(line):
                target = resolve_wikilink(name, notes)
                if target:
                    targets.append(target)
    return targets


def area_of(note):
    top = note.split("/")[0]
    return AREAS.get(top, OTHER) if "/" in note else OTHER


def label_of(note):
    name = note.rsplit("/", 1)[-1][:-3]
    if name == "README":
        return note.split("/")[0] if "/" in note else "Home"
    return name


def build_graph():
    notes = list_notes()
    graph = nx.Graph()
    graph.add_nodes_from(notes)
    for note in notes:
        for target in links_of(note, notes):
            if target in graph and target != note:
                graph.add_edge(note, target)
    return graph


def initial_positions(graph):
    """Start each area in its own sector around the home note.

    From random starting points the spring layout can settle with one area on top
    of another. Seeding each area in a separate sector, sized by its number of
    notes, keeps the areas apart; the spring layout then only refines the picture.
    """
    groups = {}
    for n in graph.nodes:
        if "/" in n:
            groups.setdefault(n.split("/")[0], []).append(n)
    order = [a for a in AREAS if a in groups] + sorted(a for a in groups if a not in AREAS)
    total = sum(len(groups[a]) ** 0.5 for a in order)

    pos, start = {"__centre__": (0.0, 0.0)}, 0.0
    for n in graph.nodes:
        if "/" not in n:
            pos[n] = (0.0, 0.0)  # top-level notes (the home README) sit in the centre
    for area in order:
        members = sorted(groups[area])
        width = 2 * math.pi * len(members) ** 0.5 / total
        mid = start + width / 2
        for i, n in enumerate(members):
            if n == f"{area}/README.md":
                angle, radius = mid, 0.5
            else:
                angle = start + width * (i + 0.5) / len(members)
                radius = 0.8 + 0.2 * (i % 3)
            pos[n] = (radius * math.cos(angle), radius * math.sin(angle))
        start += width
    return pos


def draw(graph):
    # Obsidian-like centre force: a hidden node weakly tied to every note keeps
    # unlinked notes near the rest instead of pushing them to a far ring
    layout = graph.copy()
    for n in graph.nodes:
        layout.add_edge("__centre__", n, weight=0.08)
    for u, v in graph.edges:
        layout[u][v]["weight"] = 1.0
    pos = nx.spring_layout(layout, pos=initial_positions(graph), seed=7, k=1.6 / len(layout) ** 0.5,
                           iterations=500, weight="weight")
    pos.pop("__centre__")
    degree = dict(graph.degree())

    plt.rcParams["svg.hashsalt"] = "vault-graph"  # stable ids: the file changes only when the graph does
    fig, ax = plt.subplots(figsize=(14, 10), facecolor=BACKGROUND)
    ax.set_facecolor(BACKGROUND)
    ax.axis("off")

    nx.draw_networkx_edges(graph, pos, ax=ax, edge_color=EDGE_COLOUR, width=0.6, alpha=0.6)
    nodes = list(graph.nodes)
    size = {n: 25 + 22 * min(degree[n], 40) for n in nodes}  # capped, so one big index does not dominate
    nx.draw_networkx_nodes(
        graph, pos, ax=ax, nodelist=nodes,
        node_color=[area_of(n)[1] for n in nodes],
        node_size=[size[n] for n in nodes],
        linewidths=0,
    )

    # label only the hubs, as Obsidian does when zoomed out, just below each node
    for n in nodes:
        if n.endswith("README.md") or degree[n] >= 8:
            big = n.endswith("README.md")
            ax.annotate(label_of(n), pos[n], xytext=(0, -(size[n] ** 0.5) / 2 - 3), textcoords="offset points",
                        color=LABEL_COLOUR, ha="center", va="top",
                        fontsize=10 if big else 8, fontweight="bold" if big else "normal", alpha=0.95)

    used = {area_of(n) for n in nodes}
    handles = [
        Line2D([], [], marker="o", linestyle="", markersize=8, markerfacecolor=c, markeredgewidth=0, label=l)
        for l, c in list(AREAS.values()) + [OTHER] if (l, c) in used
    ]
    legend = ax.legend(handles=handles, loc="lower center", ncol=len(handles), frameon=False,
                       bbox_to_anchor=(0.5, -0.04), fontsize=10)
    for text in legend.get_texts():
        text.set_color(LABEL_COLOUR)

    ax.set_title(f"{graph.number_of_nodes()} notes, {graph.number_of_edges()} links",
                 color=LABEL_COLOUR, fontsize=11, loc="left")
    fig.tight_layout()
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    fig.savefig(OUTPUT, facecolor=BACKGROUND, metadata={"Date": None})
    print(f"Saved {OUTPUT}: {graph.number_of_nodes()} notes, {graph.number_of_edges()} links")


if __name__ == "__main__":
    draw(build_graph())
