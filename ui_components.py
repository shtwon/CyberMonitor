import psutil
from datetime import datetime
from textual.app import ComposeResult
from textual.containers import Vertical, Horizontal
from textual.widgets import Static, ProgressBar, Label, Digits
from textual.reactive import reactive
from textual.message import Message
import random

# Try to import GPUtil, define a fallback if missing
try:
    import GPUtil
    HAS_GPUTIL = True
except ImportError:
    HAS_GPUTIL = False

class CPUWidget(Static):
    """Displays CPU usage per core."""
    
    def compose(self) -> ComposeResult:
        with Vertical(id="cpu-container"):
            yield Label("CPU CORE METRICS", classes="section-title")
            # We'll create a few progress bars for cores. 
            # Limiting to first 8 for visual clarity if many cores exist.
            core_count = psutil.cpu_count(logical=False) or 4
            display_count = min(core_count, 8) 
            
            for i in range(display_count):
                with Horizontal(classes="cpu-row"):
                    yield Label(f"CORE {i:>02}:", classes="cpu-label")
                    yield ProgressBar(total=100, show_eta=False, id=f"cpu-bar-{i}", classes="cyber-bar")
                    yield Label("0%", id=f"cpu-val-{i}", classes="cpu-value")

    def on_mount(self) -> None:
        self.set_interval(1.0, self.update_cpu)

    def update_cpu(self) -> None:
        # Get usage for all cores
        percents = psutil.cpu_percent(percpu=True)
        # Update bars
        # match the number of bars we created
        core_count = psutil.cpu_count(logical=False) or 4
        display_count = min(core_count, 8)
        
        for i in range(display_count):
            if i < len(percents):
                val = percents[i]
                bar = self.query_one(f"#cpu-bar-{i}", ProgressBar)
                label = self.query_one(f"#cpu-val-{i}", Label)
                bar.progress = val
                label.update(f"{val:>3.0f}%")

class MemoryWidget(Static):
    """Displays Clock and RAM usage."""

    def compose(self) -> ComposeResult:
        with Vertical(id="mem-container"):
            yield Label("SYSTEM TIME", classes="section-title")
            yield Digits("", id="clock")
            
            yield Label("MEMORY MATRIX", classes="section-title")
            yield ProgressBar(total=100, show_eta=False, id="ram-bar", classes="cyber-bar huge-bar")
            yield Label("RAM: N/A", id="ram-text", classes="highlight-text")

    def on_mount(self) -> None:
        self.set_interval(0.5, self.update_stats)

    def update_stats(self) -> None:
        # Clock
        now = datetime.now()
        self.query_one("#clock", Digits).update(now.strftime("%H:%M:%S"))
        
        # RAM
        mem = psutil.virtual_memory()
        self.query_one("#ram-bar", ProgressBar).progress = mem.percent
        
        used_gb = mem.used / (1024**3)
        total_gb = mem.total / (1024**3)
        self.query_one("#ram-text", Label).update(f"RAM: {used_gb:.1f}/{total_gb:.1f} GB ({mem.percent}%)")

class GPUWidget(Static):
    """Displays GPU info if available."""

    def compose(self) -> ComposeResult:
        with Vertical(id="gpu-container"):
            yield Label("NEURAL NETWORK PROCESSOR", classes="section-title")
            
            if not HAS_GPUTIL:
                yield Label("[!] GPU SENSORS OFFLINE", classes="error-text")
                yield Label("Driver: NOT DETECTED", classes="info-text")
                return

            try:
                gpus = GPUtil.getGPUs()
                if not gpus:
                    yield Label("NO DEDICATED GPU FOUND", classes="warning-text")
                else:
                    # Just show the first GPU
                    gpu = gpus[0]
                    yield Label(f"MODEL: {gpu.name}", classes="info-text small")
                    
                    yield Label("TEMPERATURE", classes="sub-title")
                    yield Digits(f"{gpu.temperature}°C", id="gpu-temp", classes="temp-digits")
                    
                    yield Label("VRAM USAGE", classes="sub-title")
                    yield ProgressBar(total=100, show_eta=False, id="gpu-vram-bar", classes="cyber-bar")
                    yield Label(f"{gpu.memoryUsed}MB / {gpu.memoryTotal}MB", id="gpu-vram-text", classes="info-text")
                    
            except Exception as e:
                yield Label(f"SENSOR ERROR: {str(e)}", classes="error-text")

    def on_mount(self) -> None:
        if HAS_GPUTIL:
            self.set_interval(2.0, self.update_gpu)

    def update_gpu(self) -> None:
        if not HAS_GPUTIL:
            return
        
        try:
            gpus = GPUtil.getGPUs()
            if gpus:
                gpu = gpus[0]
                self.query_one("#gpu-temp", Digits).update(f"{gpu.temperature}°C")
                self.query_one("#gpu-vram-bar", ProgressBar).progress = (gpu.memoryUsed / gpu.memoryTotal) * 100
                self.query_one("#gpu-vram-text", Label).update(f"{gpu.memoryUsed}MB / {gpu.memoryTotal}MB")
        except:
            pass # Fail silently in UI loop

class LogWidget(Static):
    """Simulates a system log."""
    
    MESSAGES = [
        "Neural Link: Connected",
        "Fan Speed: 4500 RPM",
        "Power Output: 98%",
        "Network Trace: 192.168.0.x detected",
        "Encryption: AES-4096 OK",
        "Packet Loss: 0.001%",
        "Mainframe: Access Granted",
        "SysCall: 0x8473 executed",
        "Memory Integrity: Verified",
        "Cybernetics: Online",
        "Scanning port 80... Closed",
        "Updating firmware...",
        "Cooling System: Active",
    ]

    def compose(self) -> ComposeResult:
        yield Label("SYSTEM LOG", classes="section-title")
        with Vertical(id="log-scroll"):
            yield Label("Initializing...", classes="log-line")
    
    def on_mount(self) -> None:
        self.set_interval(1.5, self.add_log)

    def add_log(self) -> None:
        msg = random.choice(self.MESSAGES)
        timestamp = datetime.now().strftime("[%H:%M:%S]")
        new_line = Label(f"{timestamp} {msg}", classes="log-line")
        
        container = self.query_one("#log-scroll")
        container.mount(new_line)
        new_line.scroll_visible()
        
        # Keep only last 10 lines to prevent memory bloat
        if len(container.children) > 10:
            container.children[0].remove()
