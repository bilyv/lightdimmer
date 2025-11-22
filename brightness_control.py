"""
Brightness Control Backend Module
Handles all brightness-related operations using screen-brightness-control library
"""

import screen_brightness_control as sbc
import logging
from typing import Optional

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class BrightnessController:
    """Manages screen brightness operations with error handling"""
    
    def __init__(self):
        """Initialize the brightness controller"""
        self.min_brightness = 0
        self.max_brightness = 100
        self.step_size = 10  # Default step size for increase/decrease
        
        # Test if brightness control is available
        try:
            current = self.get_brightness()
            logger.info(f"Brightness controller initialized. Current brightness: {current}%")
        except Exception as e:
            logger.error(f"Failed to initialize brightness controller: {e}")
            raise
    
    def get_brightness(self) -> int:
        """
        Get current screen brightness
        
        Returns:
            int: Current brightness level (0-100)
        """
        try:
            brightness = sbc.get_brightness()
            # If multiple monitors, get the first one
            if isinstance(brightness, list):
                brightness = brightness[0] if brightness else 50
            return int(brightness)
        except Exception as e:
            logger.error(f"Error getting brightness: {e}")
            return 50  # Return default value on error
    
    def set_brightness(self, value: int) -> bool:
        """
        Set screen brightness to a specific value
        
        Args:
            value: Brightness level (0-100)
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Clamp value between min and max
            value = max(self.min_brightness, min(self.max_brightness, value))
            sbc.set_brightness(value)
            logger.info(f"Brightness set to {value}%")
            return True
        except Exception as e:
            logger.error(f"Error setting brightness to {value}%: {e}")
            return False
    
    def increase_brightness(self, step: Optional[int] = None) -> int:
        """
        Increase brightness by step amount
        
        Args:
            step: Amount to increase (uses default step_size if None)
            
        Returns:
            int: New brightness level
        """
        if step is None:
            step = self.step_size
            
        current = self.get_brightness()
        new_brightness = min(current + step, self.max_brightness)
        self.set_brightness(new_brightness)
        return new_brightness
    
    def decrease_brightness(self, step: Optional[int] = None) -> int:
        """
        Decrease brightness by step amount
        
        Args:
            step: Amount to decrease (uses default step_size if None)
            
        Returns:
            int: New brightness level
        """
        if step is None:
            step = self.step_size
            
        current = self.get_brightness()
        new_brightness = max(current - step, self.min_brightness)
        self.set_brightness(new_brightness)
        return new_brightness
    
    def set_step_size(self, step: int) -> None:
        """
        Set the step size for increase/decrease operations
        
        Args:
            step: New step size (1-50)
        """
        self.step_size = max(1, min(50, step))
        logger.info(f"Step size set to {self.step_size}%")


# Convenience functions for direct use
def get_current_brightness() -> int:
    """Get current brightness level"""
    controller = BrightnessController()
    return controller.get_brightness()


def set_brightness_level(value: int) -> bool:
    """Set brightness to specific value"""
    controller = BrightnessController()
    return controller.set_brightness(value)
