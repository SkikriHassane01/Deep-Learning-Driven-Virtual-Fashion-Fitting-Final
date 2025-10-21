import os 
import torch
from typing import Tuple, Optional, List

# Get the absolute path of the directory containing this config.py file (src/utils)
_CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
# Get the project's root directory by going up two levels (from src/utils -> src -> project root)
PROJECT_ROOT = os.path.dirname(os.path.dirname(_CURRENT_DIR))

class Config:
    # Dataset Configuration
    DATASET_NAME: str = "mattmdjaga/human_parsing_dataset" #Hugging Face dataset
    SPLIT: str = "train" # which split to use: train, validation, test
    NUM_CLASSES: int = 18 # Hair, Face, ...
    IGNORE_INDEX: int = 255 # used for ambiguous or boundary pixels.
    
    # Image Configuration
    IMAGE_SIZE: Tuple[int, int] = (512, 512)  # Standard size for all operations
    INPUT_SIZE: Tuple[int, int] = (512, 512)  # Keeping for backward compatibility
    
    # Model Configuration
    BACKBONE: str = "resnet101" # the pre-trained base network
    
    # Training Configuration
    BATCH_SIZE: int = 10 #The number of images processed together in a single training step.
    EPOCHS: int = 5 # The total number of times the model will iterate over the entire training dataset.
    LEARNING_RATE_BACKBONE: float = 1e-4 # Lower learning rate for pre-trained layers
    LEARNING_RATE_HEAD: float = 5e-4 # Higher learning rate for the newly added layers for faster learning
    WEIGHT_DECAY: float = 5e-4 # A regularization technique that helps prevent overfitting
    GRADIENT_CLIP: float = 1.0 # Prevents exploding gradients by capping them to a maximum value.
    
    # Loss Configuration
    EDGE_WEIGHT: float = 0.4 # Emphasizes the importance of edge pixels in the loss calculation.
    
    # Paths
    MODEL_DIR: str = os.path.join(PROJECT_ROOT, "model")
    OUTPUT_DIR: str = os.path.join(MODEL_DIR, "output")
    MODEL_PATH: str = os.path.join(MODEL_DIR, "best_model.pth")
    CONFIG_PATH: str = os.path.join(MODEL_DIR, "model_config.json")
    CHECKPOINT_DIR: str = os.path.join(MODEL_DIR, "checkpoints")
    MODEL_SAVE_PATH: str = os.path.join(MODEL_DIR, "best_model.pth")
    
    # System Configuration
    SEED: int = 42 
    NUM_WORKERS: int = 10 # Number of subprocesses for data loading.
    DEVICE: torch.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    
    # Resume Training
    RESUME_FROM: Optional[str] = None 
    
    # Early Stopping
    EARLY_STOPPING_PATIENCE: int = 5
    
    # Garment Generation Configuration
    DIFFUSION_MODEL: str = "runwayml/stable-diffusion-v1-5" # used for generating new clothing from text prompts.
    INPAINT_MODEL: str = "stabilityai/stable-diffusion-2-inpainting" # used for the inpainting task (filling the masked clothing area).
    NUM_INFERENCE_STEPS: int = 25 # Number of steps for the diffusion process during inference.
    GUIDANCE_SCALE: float = 8.0  # Controls the adherence to the text prompt during generation.
    
    # Virtual Try-On Configuration
    CLOTHING_CLASSES: List[int] = [4, 5, 7]  # Upper-clothes, Skirt, Dress

    @classmethod
    def create_directories(cls):
        """Create necessary directories for outputs"""
        os.makedirs(cls.MODEL_DIR, exist_ok=True)
        os.makedirs(cls.OUTPUT_DIR, exist_ok=True)
        os.makedirs(cls.CHECKPOINT_DIR, exist_ok=True)
    
    @classmethod
    def update_device(cls, device: str = None):
        """Update device configuration"""
        if device:
            cls.DEVICE = torch.device(device)
        else:
            cls.DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu") 

# Class names and colors for human parsing
CLASS_NAMES = [
    "Background", "Hat", "Hair", "Sunglasses", "Upper-clothes", "Skirt",
    "Pants", "Dress", "Belt", "Left-shoe", "Right-shoe", "Face",
    "Left-leg", "Right-leg", "Left-arm", "Right-arm", "Bag", "Scarf"
]

CLASS_COLORS = [
    [0, 0, 0], [128, 0, 0], [255, 0, 0], [0, 85, 0], [170, 0, 51], [255, 85, 0],
    [0, 0, 85], [0, 119, 221], [85, 85, 0], [0, 85, 85], [85, 51, 0], [52, 86, 128],
    [0, 128, 0], [0, 0, 255], [51, 170, 221], [0, 255, 255], [85, 255, 170], [170, 255, 85]
]

# Add alias for backward compatibility
COLORS = CLASS_COLORS