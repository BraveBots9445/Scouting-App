"""
A scouting app for team 9445 The Brave Bots
"""
import json
import toga
import asyncio
from toga.style.pack import COLUMN, ROW


class ScoutingApp(toga.App):
    def startup(self):
        # Store match data in Toga's writable app data directory (safe for desktop & mobile)
        self.paths.data.mkdir(parents=True, exist_ok=True)
        data_file = self.paths.data / "scouting_data.json"

        match_list = []

        self.score = 0
        self.auto_score = 0
        self.defend_time = 0
        self.auto_defend_time = 0
        self.defending = False
        self.auto_defending = False

        if data_file.exists():
            try:
                with open(data_file, "r") as file:
                    match_list = json.load(file)
            except (json.JSONDecodeError, OSError):
                match_list = []

        def save_data():
            with open(data_file, "w") as file:
                json.dump(match_list, file, indent=4)

        outer_box = toga.Box(
            direction=COLUMN,
            background_color="#000000"
        )

        main_box = toga.Box(
            direction=COLUMN,
            background_color="#242424",
            margin=20,
            flex=1
        )

        auto_outer_box = toga.Box(
            direction=COLUMN,
            background_color="#000000"
        )

        auto_box = toga.Box(
            direction=COLUMN,
            background_color="#242424",
            margin=20,
            flex=1
        )

        scouting_outer_box = toga.Box(
            direction=COLUMN,
            background_color="#000000"
        )

        scouting_box = toga.Box(
            direction=COLUMN,
            background_color="#242424",
            margin=20,
            flex=1
        )

        defend_label = toga.Label(
            "Not defending",
            margin=10,
            color="#FF9700"
        )

        auto_defend_label = toga.Label(
            "Not defending",
            margin=10,
            color="#FF9700"
        )

        defend_time_label = toga.Label(
            "Defend Time: 0.0 seconds",
            margin=10,
            color="#FF9700"
        )

        auto_defend_time_label = toga.Label(
            "Autonomous Defend Time: 0.0 seconds",
            margin=10,
            color="#FF9700"
        )

        score_label = toga.Label(
            f"Points scored: {self.score}",
            margin=10,
            color="#FF9700"
        )

        auto_score_label = toga.Label(
            f"Points scored in autonomous: {self.auto_score}",
            margin=10,
            color="#FF9700"
        )

        regional_label = toga.Label(
            "Your regional:",
            width=210,
            margin=10,
            color="#FF9700"
        )

        competiton_label = toga.Label(
            "Your competition:",
            width=210,
            margin=10,
            color="#FF9700"
        )

        round_label = toga.Label(
            "Round number:",
            width=210,
            margin=10,
            color="#FF9700"
        )

        team_label = toga.Label(
            "Team number you're scouting:",
            width=210,
            margin=10,
            color="#FF9700"
        )

        self.regional_input = toga.TextInput(
            flex=1,
            margin=10,
            background_color="#404040",
            color="#FFFFFF"
        )

        self.competiton_input = toga.TextInput(
            flex=1,
            margin=10,
            background_color="#404040",
            color="#FFFFFF"
        )

        self.round_input = toga.TextInput(
            flex=1,
            margin=10,
            background_color="#404040",
            color="#FFFFFF"
        )

        self.team_input = toga.TextInput(
            flex=1,
            margin=10,
            background_color="#404040",
            color="#FFFFFF"
        )

        regional_box = toga.Box(direction=ROW, margin=5)
        regional_box.add(regional_label)
        regional_box.add(self.regional_input)

        competiton_box = toga.Box(direction=ROW, margin=5)
        competiton_box.add(competiton_label)
        competiton_box.add(self.competiton_input)

        round_box = toga.Box(direction=ROW, margin=5)
        round_box.add(round_label)
        round_box.add(self.round_input)

        team_box = toga.Box(direction=ROW, margin=5)
        team_box.add(team_label)
        team_box.add(self.team_input)

        async def timer():
            while self.defending:
                self.defend_time += 0.1
                defend_time_label.text = (
                    f"Defend Time: {round(self.defend_time, 1)} seconds"
                )
                await asyncio.sleep(0.1)

        async def auto_timer():
            while self.auto_defending:
                self.auto_defend_time += 0.1
                auto_defend_time_label.text = (
                    f"Autonomous Defend Time: {round(self.auto_defend_time, 1)} seconds"
                )
                await asyncio.sleep(0.1)

        def confirm(widget):
            self.regional = self.regional_input.value
            self.competiton = self.competiton_input.value
            self.round = self.round_input.value
            self.team = self.team_input.value

            self.main_window.content = auto_outer_box

        def score(widget):
            self.score += 1
            score_label.text = f"Points scored: {self.score}"

        def auto_score(widget):
            self.auto_score += 1
            auto_score_label.text = f"Points scored in autonomous: {self.auto_score}"

        def defend(widget):
            if not self.defending:
                self.defending = True
                defend_label.text = "Defending"
                asyncio.create_task(timer())
            else:
                self.defending = False
                defend_label.text = "Not defending"

        def auto_defend(widget):
            if not self.auto_defending:
                self.auto_defending = True
                auto_defend_label.text = "Defending"
                asyncio.create_task(auto_timer())
            else:
                self.auto_defending = False
                auto_defend_label.text = "Not defending"

        def end_auto(widget):
            self.auto_defending = False
            auto_defend_label.text = "Not defending"

            self.main_window.content = scouting_outer_box

        def end_match(widget):
            self.defending = False

            match_list.append([
                self.regional,
                self.competiton,
                self.round,
                self.team,
                self.auto_score,
                self.auto_defend_time,
                self.score,
                self.defend_time
            ])

            save_data()

            self.score = 0
            self.auto_score = 0
            self.defend_time = 0
            self.auto_defend_time = 0

            self.defending = False
            self.auto_defending = False

            score_label.text = f"Points scored: {self.score}"
            auto_score_label.text = f"Points scored in autonomous: {self.auto_score}"

            defend_label.text = "Not defending"
            auto_defend_label.text = "Not defending"

            defend_time_label.text = "Defend Time: 0.0 seconds"
            auto_defend_time_label.text = "Autonomous Defend Time: 0.0 seconds"

            self.main_window.content = outer_box

        confirm_button = toga.Button(
            "Confirm",
            on_press=confirm,
            margin=20,
            color="#000000",
            background_color="#FF9700"
        )

        auto_score_button = toga.Button(
            on_press=auto_score,
            margin=10,
            width=100,
            height=100,
            background_color="#FF9700",
            color="#FFFFFF",
            icon=toga.Icon(self.paths.app / "resources" / "score_icon")
        )

        auto_defend_button = toga.Button(
            on_press=auto_defend,
            margin=10,
            color="#000000",
            background_color="#FF9700",
            width=100,
            height=100,
            icon=toga.Icon(self.paths.app / "resources" / "defend_icon")
        )

        score_button = toga.Button(
            on_press=score,
            margin=10,
            width=100,
            height=100,
            background_color="#FF9700",
            color="#FFFFFF",
            icon=toga.Icon(self.paths.app / "resources" / "score_icon")
        )

        defend_button = toga.Button(
            on_press=defend,
            margin=10,
            color="#000000",
            background_color="#FF9700",
            width=100,
            height=100,
            icon=toga.Icon(self.paths.app / "resources" / "defend_icon")
        )

        auto_end_button = toga.Button(
            on_press=end_auto,
            margin=10,
            color="#000000",
            background_color="#FF9700",
            width=50,
            height=50,
            icon=toga.Icon(self.paths.app / "resources" / "end_auto_icon")
        )

        end_button = toga.Button(
            on_press=end_match,
            margin=10,
            color="#000000",
            background_color="#FF9700",
            width=50,
            height=50,
            icon=toga.Icon(self.paths.app / "resources" / "end_match_icon")
        )

        auto_score_box = toga.Box(direction=COLUMN, margin=20)
        auto_score_box.add(auto_score_button)
        auto_score_box.add(auto_score_label)

        auto_defend_box = toga.Box(direction=COLUMN, margin=20)
        auto_defend_box.add(auto_defend_button)
        auto_defend_box.add(auto_defend_label)
        auto_defend_box.add(auto_defend_time_label)

        score_box = toga.Box(direction=COLUMN, margin=20)
        score_box.add(score_button)
        score_box.add(score_label)

        defend_box = toga.Box(direction=COLUMN, margin=20)
        defend_box.add(defend_button)
        defend_box.add(defend_label)
        defend_box.add(defend_time_label)

        auto_spacer = toga.Box(flex=1)
        teleop_spacer = toga.Box(flex=1)

        auto_end_label = toga.Label(
            "End autonomous",
            margin=(0, 0, 5, 0),
            color="#FF9700"
        )

        end_label = toga.Label(
            "End match",
            margin=(0, 0, 5, 0),
            color="#FF9700"
        )

        auto_end_column = toga.Box(
            direction=COLUMN,
            margin=(0, 10, 10, 10)
        )
        auto_end_column.add(auto_end_label)
        auto_end_column.add(auto_end_button)

        end_column = toga.Box(
            direction=COLUMN,
            margin=(0, 10, 10, 10)
        )
        end_column.add(end_label)
        end_column.add(end_button)

        auto_end_row = toga.Box(direction=ROW)
        auto_end_row.add(toga.Box(flex=1))
        auto_end_row.add(auto_end_column)

        end_row = toga.Box(direction=ROW)
        end_row.add(toga.Box(flex=1))
        end_row.add(end_column)

        main_box.add(regional_box)
        main_box.add(competiton_box)
        main_box.add(round_box)
        main_box.add(team_box)
        main_box.add(confirm_button)

        auto_box.add(auto_score_box)
        auto_box.add(auto_defend_box)
        auto_box.add(auto_spacer)
        auto_box.add(auto_end_row)

        scouting_box.add(score_box)
        scouting_box.add(defend_box)
        scouting_box.add(teleop_spacer)
        scouting_box.add(end_row)

        outer_box.add(main_box)
        auto_outer_box.add(auto_box)
        scouting_outer_box.add(scouting_box)

        self.main_window = toga.MainWindow(
            title=self.formal_name
        )

        self.main_window.content = outer_box
        self.main_window.show()


def main():
    return ScoutingApp(icon="resources/9445_icon")
