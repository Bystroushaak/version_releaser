from textual.app import App
from textual.app import ComposeResult
from textual.binding import Binding
from textual.widgets import Input
from textual.widgets import Label
from textual.widgets import Button
from textual.widgets import TextArea
from textual.containers import HorizontalGroup
from textual import events


class NavigableTextArea(TextArea):
    """TextArea that allows navigation out with arrow keys when at edges."""

    def _on_key(self, event: events.Key) -> None:
        if event.key == "up":
            # If cursor is on the first line, allow navigation out
            if self.cursor_location[0] == 0:
                self.screen.focus_previous()
                event.prevent_default()
                event.stop()
                return
        elif event.key == "down":
            # If cursor is on the last line, allow navigation out
            line_count = len(self.text.split('\n'))
            if self.cursor_location[0] >= line_count - 1:
                self.screen.focus_next()
                event.prevent_default()
                event.stop()
                return

        super()._on_key(event)


class VersionReleaser(App):
    BINDINGS = [
        Binding("ctrl+c", "cancel", "Cancel", priority=True),
        Binding("ctrl+j", "submit", "Submit (Ctrl+Enter)", priority=True),
        Binding("ctrl+m", "submit", "Submit (Ctrl+Enter)", priority=True),
        Binding("ctrl+enter", "submit", "Submit (Ctrl+Enter)", priority=True),
        Binding("up", "focus_previous", "Focus Previous", show=False),
        Binding("down", "focus_next", "Focus Next", show=False),
    ]

    def __init__(self):
        super().__init__()

        self.version = None
        self.changelog = None
        self.last_version_was = None

    def compose(self) -> ComposeResult:
        placeholder = "Enter version.."
        if self.last_version_was:
            placeholder = f"Last version was {self.last_version_was}"
        self.version_input = Input(placeholder=placeholder, compact=True)

        if self.version:
            self.version_input.value = self.version

        self.changelog_area = NavigableTextArea(compact=True)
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

    def action_focus_next(self) -> None:
        self.screen.focus_next()

    def action_focus_previous(self) -> None:
        self.screen.focus_previous()
