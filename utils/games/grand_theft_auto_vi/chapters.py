"""Capítulos: o que abre em cada um (texto nosso, a partir dos guias do PowerPyx e do GTABase) e o troféu que o conclui."""

import re

from utils.games.grand_theft_auto_vi.schemas import Chapter, Opens, Trophy

# Cada item vem de uma frase dos guias baixados (a fonte está em comentário). `mission` é o id da missão no GTABase e é conferido no build.
# Revisado em dezembro de 2026 com as páginas atualizadas do GTABase e do PowerPyx, e com IGN e Polygon para a ordem.
OPENS: dict[int, list[Opens]] = {
    1: [
        Opens(text="Taxi fast travel works after Gone Fishing: call the taxi, set a marker on the map and pay $100 to skip the ride.", mission="gone-fishing"),  # powerpyx/fast-travel
        Opens(text="Lucia's balcony meditation after Down to Earth is optional. It does not count for Positive Mental Attitude, and 15 of the 18 meditations are enough for 100%.", mission="down-to-earth"),  # powerpyx/roadmap (corrigido: antes era dado como perdível)
        Opens(text="Starting Tourist Trap wipes your pocket cash and the Key Lento house. Put money into Family Savings before it (at least $5,000), and do not farm cash in this chapter.", mission="tourist-trap"),  # gtabase/missions/tourist-trap, powerpyx/money
    ],
    2: [
        Opens(text="After Coffee Break you can switch between Jason and Lucia in the open world.", mission="coffee-break"),  # powerpyx/switch-characters
        Opens(text="Moses unlocks: you can sell him stolen cars without trackers, and the Scooter Bros app arrives.", mission="moses"),  # powerpyx/money, roadmap
        Opens(text="Daily Driver opens garages you can buy; the garage trophy needs the 8 purchasable ones.", mission="daily-driver"),  # powerpyx/roadmap
        Opens(text="The RydeMe app replaces the taxi for fast travel."),  # powerpyx/fast-travel
        Opens(text="Prepare for Vice City only starts once you have at least $15,000 saved and the other pending Chapter 2 missions are done.", mission="prepare-for-vice-city"),  # gtabase/missions/prepare-for-vice-city
    ],
    3: [
        Opens(text="Yasmani's Jewelry Jobs unlock the Snap Gun and jewelry store robberies, which pay $10,000 to $25,000 each.", mission="yasmanis-jewelry-jobs"),  # powerpyx/roadmap, money
        Opens(text="Credit Check unlocks bank jobs and the Dye Pack Jammer you need to fence marked bills.", mission="credit-check"),  # powerpyx/100-checklist
        Opens(text="Clonin' Keys, Makin' Gs unlocks the Key Cloner and Randy's wish list of high-end cars.", mission="steal-the-zorrusso-for-randy"),  # powerpyx/money, roadmap
        Opens(text="You receive $120,000 automatically at the end of the chapter."),  # powerpyx/money
    ],
    4: [
        Opens(text="The optional mission That's Where the Money Is... unlocks large bank vault robberies, the fastest money in the game.", mission="thats-where-the-money-is"),  # powerpyx/money
        Opens(text="Bad Driver! is missable: it is gone for good once you start Power Play.", mission="bad-driver"),  # gtabase/missions/bad-driver
    ],
    5: [
        Opens(text="After the credits you go back to free-roam and the 100% Completion checklist becomes visible under Progress > Stats.", mission="the-end-of-the-road"),  # powerpyx/100-checklist, gtabase/missions
        Opens(text="For the best ending you need the couple's relationship at Hot Together, $2,000,000 in Family Savings and clean Criminal Profiles.", mission="protective-custody"),  # gtabase/missions/protective-custody, powerpyx/money
    ],
}

# Visão geral de cada capítulo: texto nosso, a partir das frases das missões do GTABase, dos guias do PowerPyx e das listas do IGN.
OVERVIEW: dict[int, dict] = {
    0: {
        "summary": "Lucia talks to a prison counselor about her arrest and her chances of early release. A flashback then shows the payday loan robbery that put her there.",
        "goal": "Learn the basics as Lucia.",
    },
    1: {
        "summary": "Jason works for Brian in the Keys with Cal and Donnie: smuggling runs, collecting rent, a dive trip for Kenton. Lucia is released early, the two set up home and open a bank account, "
        "and then Mattia's \"simple job\" ends in trouble at Vice City Hospital.",
        "goal": "Settle in the Keys, get Lucia home and survive the hospital job.",
        "unlocks": ["Taxi fast travel", "BuckMe bank account", "Meditation"],
        "side": ["Kenton's dives, Cal's fishing and Kirk's Skunk Ape hunt (night only)", "Shirley's two missions, gone once Tourist Trap starts"],  # powerpyx/strangers-freaks
    },
    2: {
        "summary": "A motel in Port Gellhorn. Lucia runs things while Jason recovers: she pays the motel bill, hunts for painkillers, gets a car from Moses and a new look. "
        "Then the two start pulling stick-ups together and need $15,000 to move to Vice City.",
        "goal": "Earn $15,000 and move to Vice City.",
        "unlocks": ["Switch between Jason and Lucia", "Moses buys stolen cars", "RydeMe fast travel", "Scooter Bros app", "Garages"],
        "side": ["Kyle, Alvan, Moses, Bret Vogel and Billy start here"],
    },
    3: {
        "summary": "Vice City. Dre'Quan, Boobie and Lucia's mother Mia help them settle while Jason picks up work from Tyrone. They meet Raul and his crew, run jobs for him, "
        "and spend the second half preparing the Cartel Heist at Sinfrontera National Bank.",
        "goal": "Pull off the Cartel Heist.",
        "unlocks": ["Snap Gun and jewelry robberies", "Bank jobs", "Key Cloner and Randy's cars", "$120,000 at the end"],
        "side": ["Yago's races, Andy, Yasmani, Randy, Tyrone, Dunk and Papa Audacity start here"],
    },
    4: {
        "summary": "Ocean Beach, with the Y Hotel as home base, a lawyer called Abe Gonzalez and odd jobs for Valentina, Raul and Dre'Quan. Raul's VCIA Takedown builds up an airport heist: "
        "Lucia trains with Nate and earns Kordell's trust, while Jason scouts the airport and flies a spy drone. Along the way Jason and Dre'Quan chase blackmail material, "
        "and a favour for Andrés pulls the couple into trouble involving Rafa. After the heist come Tie Up Loose Ends, Sunset and Starting From Zero.",
        "goal": "Pull off the airport heist and deal with what it leaves behind.",
        "unlocks": ["Large bank vaults, the fastest money"],
        "side": ["Eddie Acosta, Pilot Pete and Shayna start here"],
    },
    5: {
        "summary": "The final stretch, based at Giorgio Gallo's Tequesta Retreat: boost a car, follow a new plan, help Mattia, hunt for Giorgio's contraband with Vinny and recover a valuable "
        "shipment in Operation Savage Glory, then negotiate a legal deal with Abe. The last two missions decide the ending, one of eight, together with your Family Savings, "
        "Criminal Profile and the couple's relationship.",
        "goal": "Finish the story and pick your ending.",
        "unlocks": ["Free-roam after the credits", "The 100% checklist"],
    },
}


def build(trophies: list[Trophy], mission_ids: set[str]) -> list[Chapter]:
    """O troféu de cada capítulo é o que a PSN descreve como "Complete Chapter N."; o do último é o "Complete the final mission."."""
    by_chapter: dict[int, int] = {}
    for t in trophies:
        if m := re.fullmatch(r"Complete Chapter (\d)\.", t.description):
            by_chapter[int(m[1])] = t.id
        elif t.description == "Complete the final mission.":
            by_chapter[5] = t.id
    unknown = {o.mission for opens in OPENS.values() for o in opens if o.mission and o.mission not in mission_ids}
    if unknown:
        raise ValueError(f"OPENS aponta para missões que não existem mais no GTABase: {sorted(unknown)}")
    return [Chapter(n=n, trophy=by_chapter.get(n), opens=OPENS.get(n, []), **OVERVIEW[n]) for n in range(0, 6)]
