"""
Brightness Control Tool - Modern GUI Application
A beautiful and stable interface for controlling screen brightness on Windows
"""

import customtkinter as ctk
import tkinter as tk
from brightness_control import BrightnessController
import threading
import sys
from typing import Optional


class DimOverlay:
    """Overlay window for negative brightness (software dimming)"""
    
    def __init__(self):
        self.overlay = None
        self.opacity = 0.0
        
    def create_overlay(self):
        """Create the overlay window"""
        if self.overlay is None:
            self.overlay = tk.Toplevel()
            self.overlay.withdraw()
            self.overlay.attributes('-fullscreen', True)
            self.overlay.attributes('-topmost', True)
            self.overlay.attributes('-alpha', 0.0)
            self.overlay.overrideredirect(True)
            
            # Create solid black canvas
            self.canvas = tk.Canvas(
                self.overlay,
                bg='black',
                highlightthickness=0
            )
            self.canvas.pack(fill='both', expand=True)
            
            # Make overlay click-through using Windows API
            try:
                import ctypes
                from ctypes import wintypes
                
                # Get window handle
                hwnd = self.overlay.winfo_id()
                
                # Windows constants
                GWL_EXSTYLE = -20
                WS_EX_LAYERED = 0x00080000
                WS_EX_TRANSPARENT = 0x00000020
                
                # Get current extended style
                style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
                
                # Add layered and transparent flags
                style = style | WS_EX_LAYERED | WS_EX_TRANSPARENT
                
                # Set new extended style (makes window click-through)
                ctypes.windll.user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style)
            except Exception as e:
                print(f"Warning: Could not make overlay click-through: {e}")
    
    def set_opacity(self, opacity: float):
        """Set overlay opacity (0.0 to 1.0)"""
        self.opacity = max(0.0, min(1.0, opacity))
        if self.overlay:
            if self.opacity > 0:
                self.overlay.deiconify()
                self.overlay.attributes('-alpha', self.opacity)
            else:
                self.overlay.withdraw()
    
    def destroy(self):
        """Destroy the overlay"""
        if self.overlay:
            self.overlay.destroy()
            self.overlay = None


class BrightnessControlApp:
    """Main application class for the brightness control GUI"""
    
    def __init__(self):
        """Initialize the application"""
        # Initialize brightness controller
        try:
            self.controller = BrightnessController()
        except Exception as e:
            print(f"Error: Could not initialize brightness controller. {e}")
            sys.exit(1)
        
        # Set appearance mode and color theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Create main window
        self.root = ctk.CTk()
        self.root.title("Brightness Control Tool")
        self.root.geometry("500x750")
        self.root.resizable(False, False)
        
        # Lock for thread-safe operations
        self.update_lock = threading.Lock()
        
        # Extended brightness range (-50 to 100)
        self.min_brightness = -50
        self.max_brightness = 100
        self.current_brightness = self.controller.get_brightness()
        
        # Initialize overlay for negative brightness and dim mode
        self.overlay = DimOverlay()
        self.overlay.create_overlay()
        
        # Build the UI
        self._create_ui()
        
        # Update display with current brightness
        self._refresh_brightness_display()
        
        # Handle window close event
        self.root.protocol("WM_DELETE_WINDOW", self._on_shutdown)
    
    def _create_ui(self):
        """Create the user interface components"""
        
        # Main container with padding
        main_frame = ctk.CTkFrame(self.root, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=30, pady=30)
        
        # Title
        title_label = ctk.CTkLabel(
            main_frame,
            text="🔆 Brightness Control",
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color="#4A9EFF"
        )
        title_label.pack(pady=(0, 30))
        
        # Brightness display card
        display_frame = ctk.CTkFrame(
            main_frame,
            fg_color=("#E0E0E0", "#2B2B2B"),
            corner_radius=20,
            border_width=2,
            border_color=("#4A9EFF", "#1E5A8E")
        )
        display_frame.pack(fill="x", pady=(0, 30))
        
        # Current brightness percentage
        self.brightness_label = ctk.CTkLabel(
            display_frame,
            text="50%",
            font=ctk.CTkFont(size=72, weight="bold"),
            text_color=("#2B2B2B", "#FFFFFF")
        )
        self.brightness_label.pack(pady=20)
        
        self.status_label = ctk.CTkLabel(
            display_frame,
            text="Current Brightness",
            font=ctk.CTkFont(size=16),
            text_color=("#666666", "#AAAAAA")
        )
        self.status_label.pack(pady=(0, 20))
        
        # Slider for precise control
        slider_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        slider_frame.pack(fill="x", pady=(0, 20))
        
        slider_label = ctk.CTkLabel(
            slider_frame,
            text="Precise Control (-50% to 100%)",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        slider_label.pack(pady=(0, 10))
        
        self.brightness_slider = ctk.CTkSlider(
            slider_frame,
            from_=-50,
            to=100,
            number_of_steps=150,
            command=self._on_slider_change,
            width=400,
            height=20,
            button_color="#4A9EFF",
            button_hover_color="#357ABD",
            progress_color="#4A9EFF"
        )
        self.brightness_slider.pack(pady=(0, 10))
        self.brightness_slider.set(self.controller.get_brightness())
        
        # Control buttons frame
        buttons_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        buttons_frame.pack(fill="x", pady=(0, 30))
        
        # Increase button
        self.increase_btn = ctk.CTkButton(
            buttons_frame,
            text="⬆ Increase Brightness",
            command=self._on_increase,
            font=ctk.CTkFont(size=16, weight="bold"),
            height=60,
            fg_color="#4CAF50",
            hover_color="#45A049",
            corner_radius=15
        )
        self.increase_btn.pack(fill="x", pady=(0, 15))
        
        # Decrease button
        self.decrease_btn = ctk.CTkButton(
            buttons_frame,
            text="⬇ Decrease Brightness",
            command=self._on_decrease,
            font=ctk.CTkFont(size=16, weight="bold"),
            height=60,
            fg_color="#FF9800",
            hover_color="#E68900",
            corner_radius=15
        )
        self.decrease_btn.pack(fill="x", pady=(0, 15))
        
        # Shutdown button (removed dim mode button)
        self.shutdown_btn = ctk.CTkButton(
            buttons_frame,
            text="⏻ Shutdown & Exit",
            command=self._on_shutdown,
            font=ctk.CTkFont(size=16, weight="bold"),
            height=60,
            fg_color="#F44336",
            hover_color="#D32F2F",
            corner_radius=15
        )
        self.shutdown_btn.pack(fill="x")
        
        # Footer info
        info_label = ctk.CTkLabel(
            main_frame,
            text="Negative values use overlay for extra dimming • Cursor works in negative mode",
            font=ctk.CTkFont(size=11),
            text_color=("#888888", "#666666")
        )
        info_label.pack(pady=(10, 0))
    
    def _on_increase(self):
        """Handle increase brightness button click"""
        def update():
            with self.update_lock:
                new_brightness = min(self.current_brightness + 10, self.max_brightness)
                self._set_extended_brightness(new_brightness)
                self._update_display(new_brightness)
        
        # Run in background thread to keep UI responsive
        threading.Thread(target=update, daemon=True).start()
    
    def _on_decrease(self):
        """Handle decrease brightness button click"""
        def update():
            with self.update_lock:
                new_brightness = max(self.current_brightness - 10, self.min_brightness)
                self._set_extended_brightness(new_brightness)
                self._update_display(new_brightness)
        
        # Run in background thread to keep UI responsive
        threading.Thread(target=update, daemon=True).start()
    
    def _on_slider_change(self, value):
        """Handle slider value change"""
        def update():
            with self.update_lock:
                brightness_value = int(value)
                self._set_extended_brightness(brightness_value)
                # Update only the label, not the slider to avoid recursion
                self.root.after(0, lambda: self.brightness_label.configure(text=f"{brightness_value}%"))
        
        # Run in background thread
        threading.Thread(target=update, daemon=True).start()
    
    def _set_extended_brightness(self, value: int):
        """Set brightness including negative values using overlay"""
        self.current_brightness = max(self.min_brightness, min(self.max_brightness, value))
        
        if self.current_brightness >= 0:
            # Normal brightness range - use hardware control
            self.controller.set_brightness(self.current_brightness)
            self.overlay.set_opacity(0.0)
        else:
            # Negative brightness - set hardware to 0 and use overlay
            self.controller.set_brightness(0)
            # Calculate overlay opacity (0 to -50 maps to 0.0 to 1.0)
            opacity = abs(self.current_brightness) / 50.0
            self.overlay.set_opacity(opacity)
    
    def _on_shutdown(self):
        """Handle shutdown button click and window close"""
        print("Shutting down application...")
        print("Brightness control returned to Windows")
        self.overlay.destroy()
        self.root.quit()
        self.root.destroy()
    
    def _update_display(self, brightness: int):
        """
        Update the brightness display
        
        Args:
            brightness: Current brightness value (-50 to 100)
        """
        # Schedule UI updates in main thread
        self.root.after(0, lambda: self.brightness_label.configure(text=f"{brightness}%"))
        self.root.after(0, lambda: self.brightness_slider.set(brightness))
    
    def _refresh_brightness_display(self):
        """Refresh the display with current brightness"""
        current = self.controller.get_brightness()
        self._update_display(current)
    
    def run(self):
        """Start the application main loop"""
        print("Brightness Control Tool started")
        print("Current brightness:", self.controller.get_brightness(), "%")
        self.root.mainloop()


def main():
    """Main entry point"""
    try:
        app = BrightnessControlApp()
        app.run()
    except Exception as e:
        print(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
