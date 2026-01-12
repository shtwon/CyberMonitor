from textual.app import App, ComposeResult
from textual.containers import Container, Vertical
from textual.widgets import Header, Footer, Static

from ui_components import CPUWidget, MemoryWidget, GPUWidget, LogWidget

class CachyHUDApp(App):
    """A Cyberpunk System Monitor for Linux."""

    CSS_PATH = "cachyhud.tcss"
    BINDINGS = [
        ("q", "quit_app", "Quit System"),
    ]

    def compose(self) -> ComposeResult:
        # Custom Header
        yield Static("CACHY_HUD v1.0 // SYSTEM MONITOR // NEURAL INTERFACE LINKED", id="app-header")
        
        # Main Grid area (3 columns defined in CSS)
        with Container(id="main-container"):
            yield CPUWidget()
            yield MemoryWidget()
            yield GPUWidget()
            
        # Bottom Log
        yield LogWidget()
        
        # Footer help strip
        yield Static("PRESS 'q' TO TERMINATE CONNECTION", id="footer-help")

    def action_quit_app(self) -> None:
        """Exit the app with style."""
        self.exit()

if __name__ == "__main__":
    app = CachyHUDApp()
    app.run()
