#! /usr/bin/env python3
from textual.app import App, ComposeResult
from textual.containers import HorizontalGroup, VerticalScroll, VerticalGroup
from textual.widgets import Footer, Header, Input, TextArea, Label, Button
from textual.binding import Binding
from textual import events


class SubmittableInput(Input):
    """Input that can submit with Ctrl+Enter"""

    def on_key(self, event: events.Key) -> None:
        if event.key in ("ctrl+enter", "ctrl+m", "ctrl+j"):
            self.post_message(self.Submitted(self, self.value))
            event.stop()


class SubmittableTextArea(TextArea):
    """TextArea that can submit with Ctrl+Enter"""

    async def _on_key(self, event: events.Key) -> None:
        """Intercept Ctrl+Enter before _on_key processes it"""
        self.app.notify(f"_on_key caught: {event.key}, control={getattr(event, 'control', 'NO ATTR')}")
        print("asd")

        # Check for ctrl+enter variations
        if event.key in ("ctrl+enter", "ctrl+m", "ctrl+j"):
            self.app.notify("Matched! Calling handle_ok")
            self.app.handle_ok()
            event.stop()
            event.prevent_default()
            return

        # Let parent handle normal keys
        await super()._on_key(event)





class VersionReleaser(App):
    BINDINGS = [
        ("ctrl+c", "cancel", "Cancel"),
        Binding("ctrl+j", "submit", "Submit (Ctrl+Enter)", priority=True),
        Binding("ctrl+enter", "submit", "Submit (Ctrl+Enter)", priority=True),
    ]


    def compose(self) -> ComposeResult:
        # Store direct references to widgets
        self.version_input = SubmittableInput(placeholder="Enter version..", compact=True)
        self.changelog_area = SubmittableTextArea(compact=True)

        yield HorizontalGroup(
            Label("Version: "),
            self.version_input
        )
        yield self.changelog_area
        yield HorizontalGroup(
            Button("Ok", variant="primary", id="ok", compact=True),
            Button("Cancel", id="cancel", compact=True),
        )

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Route button clicks to specific handlers"""
        button_id = event.button.id
        if button_id == "ok":
            self.handle_ok()
        elif button_id == "cancel":
            self.handle_cancel()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        """Handle input submission (Ctrl+Enter in input field)"""
        self.handle_ok()

    def handle_ok(self) -> None:
        """Handle OK button click"""
        # Get data from widgets using direct references
        version = self.version_input.value
        changelog = self.changelog_area.text

        # Process the data (for now, just log it)
        self.notify(f"Version: {version}")
        self.notify(f"Changelog length: {len(changelog)} chars")

        # TODO: Update version files and changelog files

    def handle_cancel(self) -> None:
        """Handle Cancel button click"""
        self.exit()

    def action_cancel(self) -> None:
        """Handle Ctrl+C binding"""
        self.handle_cancel()

    def action_submit(self) -> None:
        """Handle Ctrl+J (Ctrl+Enter) binding"""
        # Only submit if we're in the input or textarea
        focused = self.focused
        if focused == self.version_input or focused == self.changelog_area:
            self.handle_ok()



def main():
    app = VersionReleaser()
    app.run()


if __name__ == "__main__":
    main()
