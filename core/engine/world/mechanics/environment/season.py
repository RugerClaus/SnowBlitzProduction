from core.state.ApplicationLayer.Mechanics.Season.state import SEASON_STATE
from core.state.ApplicationLayer.Mechanics.Season.statemanager import SeasonStateManager


class Season:

    YEAR_LENGTH = 100
    SEASON_LENGTH = YEAR_LENGTH // 4

    def __init__(self, dayc, env, initial_season="winter"):

        self.dayc = dayc
        self.dayc.season = self
        self.env = env

        self.state = SeasonStateManager()

        self.min = 0
        self.max = 0

        self.manual_override = None

        season_states = {
            "winter": SEASON_STATE.WINTER,
            "world": SEASON_STATE.SPRING,
            "spring": SEASON_STATE.SPRING,
            "summer": SEASON_STATE.SUMMER,
            "autumn": SEASON_STATE.AUTUMN,
            "fall": SEASON_STATE.AUTUMN
        }

        target = season_states.get(initial_season)

        if target is None:
            raise ValueError(
                f"Unknown initial season: {initial_season}"
            )

        # Initialize through explicitly permitted transitions.
        transitions = {
            SEASON_STATE.WINTER: SEASON_STATE.SPRING,
            SEASON_STATE.SPRING: SEASON_STATE.SUMMER,
            SEASON_STATE.SUMMER: SEASON_STATE.AUTUMN,
            SEASON_STATE.AUTUMN: SEASON_STATE.WINTER
        }

        while self.state.state != target:
            current = self.state.state
            self.state.set_state(transitions[current])

        self.manual_override = initial_season

    def winter(self):
        self.min = -20
        self.max = 2

        self.dayc.day_length = 40000
        self.dayc.night_length = 60000

    def spring(self):
        self.min = 0
        self.max = 20

        self.dayc.day_length = 50000
        self.dayc.night_length = 50000

    def summer(self):
        self.min = 22
        self.max = 38

        self.dayc.day_length = 60000
        self.dayc.night_length = 40000

    def autumn(self):
        self.min = 5
        self.max = 21

        self.dayc.day_length = 50000
        self.dayc.night_length = 50000

    def update(self):
        self.update_season()

        if self.state.is_state(SEASON_STATE.WINTER):
            self.winter()

        elif self.state.is_state(SEASON_STATE.SPRING):
            self.spring()

        elif self.state.is_state(SEASON_STATE.SUMMER):
            self.summer()

        elif self.state.is_state(SEASON_STATE.AUTUMN):
            self.autumn()

    def update_season(self):

        if self.manual_override is not None:
            return

        day_of_year = self.dayc.day % self.YEAR_LENGTH

        if day_of_year < self.SEASON_LENGTH:
            new_season = SEASON_STATE.WINTER

        elif day_of_year < self.SEASON_LENGTH * 2:
            new_season = SEASON_STATE.SPRING

        elif day_of_year < self.SEASON_LENGTH * 3:
            new_season = SEASON_STATE.SUMMER

        else:
            new_season = SEASON_STATE.AUTUMN

        if not self.state.is_state(new_season):
            self.state.set_state(new_season)


    def advance_season(self):

        transitions = {
            SEASON_STATE.WINTER: SEASON_STATE.SPRING,
            SEASON_STATE.SPRING: SEASON_STATE.SUMMER,
            SEASON_STATE.SUMMER: SEASON_STATE.AUTUMN,
            SEASON_STATE.AUTUMN: SEASON_STATE.WINTER
        }

        current = self.state.state

        next_season = transitions.get(current)

        if next_season is None:
            return

        self.state.set_state(next_season)

        self.manual_override = None

        print(
            "SEASON ADVANCED:",
            current,
            "->",
            next_season
        )
