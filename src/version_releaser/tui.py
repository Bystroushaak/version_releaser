from textual.app import App
from textual.app import ComposeResult
from textual.binding import Binding
from textual.widgets import Input
from textual.widgets import Label
from textual.widgets import Button
from textual.widgets import TextArea
from textual.containers import HorizontalGroup


class VersionReleaser(App):
    BINDINGS = [
        Binding("ctrl+c", "cancel", "Cancel", priority=True),
        Binding("ctrl+j", "submit", "Submit (Ctrl+Enter)", priority=True),
        Binding("ctrl+m", "submit", "Submit (Ctrl+Enter)", priority=True),
        Binding("ctrl+enter", "submit", "Submit (Ctrl+Enter)", priority=True),
    ]

    def __init__(self):
        super().__init__()

        self.version = None
        self.changelog = None

    def compose(self) -> ComposeResult:
        self.version_input = Input(placeholder="Enter version..", compact=True)
        if self.version:
            self.version_input.value = self.version

        self.changelog_area = TextArea(compact=True)
        if self.changelog:
            self.changelog_area.text = self.changelog

        yield HorizontalGroup(Label("Version: "), self.version_input)
        yield self.changelog_area
        yield HorizontalGroup(
            Button("Ok", variant="primary", id="ok", compact=True),
            Button("Cancel", id="cancel", compact=True),
        )

    def on_button_pressed(self, event: Button.Pressed) -> None:
        button_id = event.button.id
        if button_id == "ok":
            self.handle_ok()
        elif button_id == "cancel":
            self.handle_cancel()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        self.handle_ok()

    def handle_ok(self) -> None:
        self.version = self.version_input.value
        self.changelog = self.changelog_area.text
        self.exit()

    def handle_cancel(self) -> None:
        self.version = None
        self.changelog = None
        self.exit()

    def action_cancel(self) -> None:
        self.handle_cancel()

    def action_submit(self) -> None:
        focused = self.focused
        if focused == self.version_input or focused == self.changelog_area:
            self.handle_ok()
