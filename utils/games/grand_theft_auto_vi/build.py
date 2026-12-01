from pathlib import Path

from utils.common.export import export_dataset
from utils.common.html_md import fetch_full_markdown_if_missing
from utils.common.paths import raw_dir
from utils.common.schemas import GameMeta
from utils.games.grand_theft_auto_vi import chapters, images, missions, story, trophies
from utils.games.grand_theft_auto_vi.constants import GAME, LINKS, NAME, SOURCE_URLS, SOURCES
from utils.games.grand_theft_auto_vi.schemas import StoryDataset


DISCREPANCIES = [
    "Story length: GTABase says about 50 to 80 hours, PowerPyx says 60 to 80 and Polygon \"well over 50\".",
    "Mission count: GTABase says 109 main missions and 26 optional ones, but its own list shows 108 numbered and 27 optional (its numbering skips #76). "
    "The game's Story Recap, which Polygon follows, lists 93 and leaves out short story tasks such as Play Nurse and Send Money to Lorena. "
    "This guide lists all 108 main entries from GTABase, numbered in order, so its numbers do not match GTABase's own.",
    "Order: the game is not linear and the sources order the first three chapters differently. South Leonida Real Estate, for example, is 6th in Polygon's Story Recap list "
    "but near the end of Chapter 3 in GTABase and IGN. This guide follows GTABase, except in Chapters 4 and 5, where IGN and Polygon agree on another order: "
    "Too Much Baggage comes after Dirty Work, and VC Baby before Doggie Bag.",
    "Names: a mission can show a different label on the map than its name once you start it, and some names changed after launch. GTABase now calls Painkiller Supplier \"Got Pills?\", "
    "Take Care of Jason \"Play Nurse\" and Steal the Zorrusso for Randy \"Clonin' Keys, Makin' Gs\". Each mission lists its other names, and the search finds them.",
    "PowerPyx still lists some Chapter 4 and 5 missions that GTABase, IGN and Polygon do not (Call Nate, Nate Will Be in Touch, Heist Plans in Place, Rafa's Kidnapping, "
    "Call Valentina Back, Pay Abe's Fee). IGN also lists Blood Sweat and Gear after Making Gainz; GTABase and Polygon do not. "
    "Unfinished Business (Chapter 5) is in GTABase and PowerPyx only, and Honest Abe is missing from Polygon's list.",
]


def run() -> list[Path]:
    """fetch (.md -> data/raw) -> process -> JSONs em frontend/public/data/grand-theft-auto-vi."""
    # html_md (e não trafilatura): mantém títulos, tabelas e imagens das páginas.
    for name, url in SOURCE_URLS.items():
        fetch_full_markdown_if_missing(url, raw_dir(GAME) / name)
    print(f"[{GAME}] fontes em {raw_dir(GAME)}")
    for source, not_yet in missions.fetch().items():
        if not_yet:
            print(f"[{GAME}] {source}: missões sem página ainda (404): {', '.join(not_yet)}")

    trophy_data = trophies.dataset(trophies.markdown())
    mission_list, unmatched = story.build()
    if unmatched:
        print(f"[{GAME}] missões do GTABase sem par no PowerPyx: {', '.join(unmatched)}")
    images.characters()
    images.icons()
    return [
        export_dataset(GAME, "meta.json", GameMeta(name=NAME, sources=SOURCES, links=LINKS)),
        export_dataset(GAME, "story.json", StoryDataset(chapters=chapters.build(trophy_data.trophies, {m.id for m in mission_list}), missions=mission_list, discrepancies=DISCREPANCIES)),
        export_dataset(GAME, "trophies.json", trophy_data),
    ]
