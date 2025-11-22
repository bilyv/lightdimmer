# Brightness Control Tool 🔆

A beautiful and stable Python desktop application for controlling screen brightness on Windows. Features a modern dark-themed GUI with smooth controls for adjusting brightness levels.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## Features

✨ **Modern GUI Interface**
- Dark theme with glassmorphism design
- Smooth animations and hover effects
- Real-time brightness percentage display
- Responsive and stable interface

🎛️ **Extended Brightness Control**
- **Range from -50% to 100%**: Go below hardware minimum for extra dimming
- Large increase/decrease buttons (10% increments)
- Precision slider for exact brightness control
- Thread-safe operations for smooth performance
- Automatic boundary protection (-50 to 100%)
- **Negative values use software overlay** for dimming beyond hardware limits
- **Cursor fully functional** even in negative brightness mode

🔌 **Easy Shutdown**
- One-click shutdown button
- Returns brightness control to Windows
- Clean exit with no background processes

## System Requirements

- **Operating System**: Windows 10/11
- **Python**: 3.8 or higher
- **Display**: Brightness control must be supported by your monitor

## Installation

1. **Clone or download this repository**

2. **Navigate to the project directory**
   ```powershell
   cd C:\Users\ELOHOME\OneDrive\Desktop\lab
   ```

3. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

## Usage

### Running the Application

Simply run the main GUI application:

```powershell
python gui_app.py
```

### Controls

- **⬆ Increase Brightness**: Increases brightness by 10% (max 100%)
- **⬇ Decrease Brightness**: Decreases brightness by 10% (min -50%)
- **Slider**: Drag for precise control (-50% to 100%)
- **⏻ Shutdown & Exit**: Close app and return control to Windows

### Extended Brightness Range

**Positive Values (0% to 100%)**: Uses your hardware's native brightness control for normal adjustment.

**Negative Values (-50% to 0%)**: When you go below 0%, the application:
1. Sets hardware brightness to 0%
2. Creates a click-through translucent black overlay on your screen
3. The lower the value, the darker the overlay (more dimming)
4. **Your cursor and all applications work normally** - the overlay doesn't block interaction

This allows you to dim your screen **beyond the hardware minimum**, perfect for:
- Late night work
- Reducing eye strain
- Very dark room environments
- Displays with high minimum brightness

### Features in Detail

**Automatic Clamping**: The tool automatically prevents brightness from going below 0% or above 100%, even with rapid button clicks.

**Thread-Safe Updates**: All brightness changes happen in background threads, keeping the UI responsive and preventing freezes.

**Real-Time Feedback**: The percentage display and slider update instantly to reflect changes.

## File Structure

```
lab/
├── gui_app.py              # Main GUI application
├── brightness_control.py   # Brightness control backend
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Troubleshooting

### "Could not initialize brightness controller"

This usually means your display doesn't support software brightness control. Try:
- Updating your graphics drivers
- Checking if your monitor supports DDC/CI
- Running as administrator

### Brightness not changing

- Ensure you're not running other brightness control software
- Check Windows Display Settings for conflicts
- Try restarting the application

### GUI not appearing

- Verify all dependencies are installed: `pip install -r requirements.txt`
- Ensure you're running Python 3.8 or higher
- Check for any error messages in the console

## Dependencies

- **customtkinter** (5.2.0+): Modern, customizable UI framework
- **screen-brightness-control** (0.22.0+): Cross-platform brightness control
- **Pillow** (10.0.0+): Image processing support for CustomTkinter

## Development

### Backend Module (`brightness_control.py`)

The `BrightnessController` class provides:
- `get_brightness()`: Returns current brightness (0-100)
- `set_brightness(value)`: Sets brightness to specific value
- `increase_brightness(step)`: Increases by step amount
- `decrease_brightness(step)`: Decreases by step amount

### GUI Module (`gui_app.py`)

Built with CustomTkinter for a modern, native-looking interface with:
- Dark theme optimized for comfortable viewing
- Responsive design that prevents UI freezing
- Clean shutdown handling

## License

MIT License - Feel free to use and modify as needed.

## Credits

- Built with [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)
- Uses [screen-brightness-control](https://github.com/Crozzers/screen_brightness_control)

---

**Note**: This tool is designed for Windows systems. Brightness control capabilities depend on your hardware and drivers.
