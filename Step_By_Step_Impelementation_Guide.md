# Step 1: The Foundation (Utilities)
You need to handle data and configuration before you can build or train any models.

1. **utils/config.py**
Start here. This file will manage all your project settings, like file paths, model hyperparameters (learning rate, batch size), and image dimensions. Centralizing configuration makes your project much easier to manage.

- It holds configurations for the dataset, image sizes, and model architecture (like using "resnet101").
- It contains all hyperparameters for training, such as batch size, learning rate, and epochs.
- It defines all file paths for saving models, outputs, and checkpoints.
- It includes settings for advanced features like early stopping and which Stable Diffusion models to use.
- Finally, it provides lists of class names and corresponding colors for visualizing the segmentation results.

2. **utils/data_loader.py**
This script provides a complete pipeline for loading and preparing a human parsing dataset for a PyTorch model. It defines data augmentation and normalization transforms for training and validation using the Albumentations library. A custom HumanParsingDataset class is implemented to process images and segmentation masks from the Hugging Face datasets library. The script includes a function to split the data and create separate DataLoader instances for training and validation. A final helper function simplifies this setup by using parameters from a central configuration object.

3. **utils/image_processing.py**
This script provides an ImageProcessor class with a suite of static methods for comprehensive image manipulation. It handles conversions between PyTorch tensors, NumPy arrays, and Pillow images, including essential preprocessing like resizing and normalization. The class includes functions to create, blur, and apply segmentation masks, which are crucial for virtual try-on applications. It also features utilities for blending images based on these masks and applying specific colors to designated regions. Finally, it contains helper functions to preprocess images for model input and post-process model predictions into segmentation maps.

# Step 2: The Core Model Architecture
define the neural network itself. The virtual try-on process depends on first understanding the person's image.

1. **models/human_parser.py**
This script defines two key components for a human parsing model. First, the ASPP module processes input features in parallel using convolutions at different scales (atrous rates) to capture rich contextual information. The outputs from these parallel branches are then concatenated and fused into a single powerful feature map. This feature map is passed to the SelfCorrectionModule, which has two functions. It first predicts the boundaries or edges between different body parts. Finally, it uses these predicted edges to refine the initial segmentation, producing a more accurate and boundary-aware final output.

# Step 3: The Training Infrastructure

1. **training/losses.py & training/metrics.py**
- **losses.py**: This script defines several custom loss functions tailored for semantic segmentation. The main EdgeAwareLoss calculates a composite loss by combining cross-entropy for both coarse and refined predictions with a binary cross-entropy loss for edge detection, which it computes on-the-fly. To handle class imbalance, it provides a FocalLoss that focuses training on difficult-to-classify pixels. It also includes a DiceLoss to directly optimize the overlap between predicted and ground-truth masks. Finally, a CombinedLoss function allows for a simple weighted sum of standard cross-entropy and dice losses.

- **metrics.py**
This script provides a static Metrics class for evaluating segmentation model performance using NumPy arrays. It implements standard metrics such as mean Intersection over Union (mIoU), pixel accuracy, per-class accuracy, and the Dice coefficient. The script also includes a function to compute a confusion matrix. A comprehensive helper function aggregates all these metrics into a single dictionary for convenient reporting. Finally, it offers a utility to print a formatted summary of the results, highlighting the best and worst-performing classes.

2. **training/trainer.py**
This script defines a comprehensive training pipeline encapsulated within a Trainer class. It orchestrates the model's training loop, which includes a training step with custom loss calculation and mixed-precision support, and a validation step to compute loss and mIoU. The script features a CheckpointManager to save and resume training states, preventing loss of progress. It also incorporates an EarlyStopping mechanism to halt training if the validation performance stagnates, thus preventing overfitting. The main train method runs the entire process, saving the best model based on validation mIoU.

After these steps, you would have a trained human parsing model. You would then repeat a similar process for the garment_generator.py model and finally implement virtual_tryon.py to combine them. The run_*.py scripts would be the final step to make everything easily executable.

3. **garment_generator.py**
This script defines a SimpleGarmentGenerator class that leverages a pre-trained Stable Diffusion model to create images of clothing from text prompts. During initialization, it loads the specified model from Hugging Face and configures it for the available device (GPU or CPU), applying memory optimizations for CUDA. The main generate_outfit method enhances a user's prompt with fashion-specific keywords and uses a negative prompt to improve image quality. It then calls the diffusion pipeline to produce a single PIL image. The class also includes a convenience method for generating a batch of images from a list of prompts.

4. **virtual_tryon.py**
This script implements an end-to-end VirtualTryOnPipeline that combines human segmentation with generative AI for a virtual try-on application. It initializes by loading two key models: a custom-trained human parser and a pre-trained Stable Diffusion inpainting model. The main workflow first segments an input image of a person to create a precise mask over the existing clothing. This mask, along with the original image and a text prompt describing the desired new garment, is then fed to the inpainting model to generate the new clothing. Finally, the pipeline smoothly blends the generated garment onto the original image and includes robust fallback mechanisms for both segmentation and generation.

5. **visualization.py**
This script provides a Visualizer class with a comprehensive suite of static methods for creating and saving various visualizations. It can generate detailed comparison plots showing a model's segmentation predictions against ground truth masks, including an overlay and mIoU scores. A key feature is its ability to create a multi-panel figure that visualizes the entire virtual try-on process, from the original image to the final result. The class also includes functions to plot training metrics like loss and mIoU over epochs. Finally, it contains helper utilities to save generated images and batch results to disk with descriptive filenames.

6. **inference/predictor.py**
This script provides a Predictor class that serves as a production-ready interface for the human parsing model. During initialization, it loads the model architecture, pre-trained weights from a checkpoint, and the necessary preprocessing configuration for inference. The core predict method takes a raw image, applies the required transformations, runs inference, and returns the final segmentation mask resized to the original image dimensions. It also includes convenience methods for batch prediction and for extracting detailed class-wise statistics, such as pixel counts and confidence scores. Finally, a visualization utility is provided to generate and save an image with the predicted segmentation mask overlaid for easy inspection.

# Step 4: test scripts
1. **run_human_parsing.py**
This script serves as the main command-line entry point for the human parsing pipeline, offering a menu-driven interface. It allows the user to choose between three primary modes: training a new model, resuming a previous training session from a checkpoint, or running inference with a pre-trained model. The inference mode includes functionality to download a test image from the internet or generate a simple one, after which it processes the image and saves a visualization of the segmentation results. The training modes handle the setup of data loaders and the model before initiating the Trainer class to start the training loop. The script manages all necessary configurations and file paths, providing a user-friendly way to interact with the entire project.

2. **run_garment_generation.py**
This script serves as a straightforward command-line entry point for the garment generation workflow. It initializes the SimpleGarmentGenerator, which is built on top of a Stable Diffusion model. The script then iterates through a hardcoded list of descriptive text prompts, such as "elegant red evening dress." For each prompt, it calls the generator to create a corresponding clothing image. Finally, it saves each successfully generated image to the outputs/garment_generation directory with a descriptive filename and prints a summary of the process.

3. **run_virtual_tryon.py**
This script serves as the main command-line entry point for the complete virtual try-on workflow. It begins by downloading a test image of a person and initializing the VirtualTryOnPipeline, which integrates both the human parser and the generative inpainting model. The script then iterates through a predefined list of text prompts describing different articles of clothing. For each prompt, it executes the full try-on process on the downloaded image. Finally, it saves each generated composite image to the outputs/virtual_tryon directory and prints a summary of the successful operations.

# Step 5: Web Application Integration

### 1. Django Project Creation
Creates Django project structure with settings, URLs, and WSGI configuration.
```python
# 1. Create Django project
django-admin startproject virtualtryon_web .

# verify installation
python manager.py runserver
```

### 2. Create App
Creates a Django app that will contain models, views, and business logic for the virtual try-on functionality.
```python
# Create app for try-on functionality
python manage.py startapp tryon_app
```

#### 3. Update Settings
Edit settings.py to register app.
Registers our app, sets up paths for ML code integration, and configures media/static file handling.
- update the installed app
```python
INSTALLED_APPS = [
    ## Default Django Apps
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    ---> Add this
    ## Custom Apps
    'tryon_app'
]
```

- in the template add this 
```python
TEMPLATES = [
    ...
    'DIRS': [BASE_DIR / 'templates'],
    ....
]
```

- add static and media file 
```python
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

- add file upload setting 
```python 
FILE_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024 * 1024  # 10MB
DATA_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024 * 1024   # 10MB
```

- add AI Model Configuration
```python
# AI Model Configuration
MODEL_ROOT = BASE_DIR.parent / 'model'
HUMAN_PARSER_MODEL_PATH = MODEL_ROOT / 'human_parser_model.pth'
```
- Authentication settings

```python
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'index'
LOGOUT_REDIRECT_URL = 'index'
```
* `LOGIN_URL = 'login'` — where Django sends unauthenticated users (e.g., when @login_required is used).
* `LOGIN_REDIRECT_URL = 'index'` — default destination after a successful login when no next param is provided.
* `LOGOUT_REDIRECT_URL = 'index'` — page to send users to after they log out.


- Logging Configuration
```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'INFO',
    },
    'loggers': {
        'tryon_app': {
            'handlers': ['console'],
            'level': 'INFO',
            'propagate': False,
        },
    },
}
```
#### 4. Create Directories
 Creates directory structure for media files, static assets, and templates.
```bash
mkdir -p media/uploads media/results
mkdir -p static/css static/js static/images
mkdir -p templates/registration
```
#### 5.  Define Models
Defines models to store user uploads and virtual try-on results.
#### 6. Register Models in Admin
Makes our models visible and manageable in Django admin interface.
#### 7. Create Migrations and Database
Creates database schema based on our models and sets up an admin user.
```python
# Create migrations
python manage.py makemigrations

# Apply migrations (creates database)
python manage.py migrate

# Create superuser for admin access
python manage.py createsuperuser
# Follow prompts to create username, email, password
```
#### 8. ML Service Layer
Creates service layer to encapsulate ML model initialization and processing.

clean, robust service that tries to use the full AI pipeline when possible, logs detailed diagnostics, and falls back to a simple transformation when dependencies or models are missing.

#### 9. Create Views
Creates views for home page, generation interface, and API processing endpoint. and user authentication

#### 10. Configure URLs
Sets up URL routing for application views and Django's built-in auth views.

#### 11. Templates
Creates HTML templates for the web interface, with base layout and specific views.

#### 12. Create JavaScript
Handles AJAX submission of try-on form and updates UI with results.

#### 13. Create CSS
Adds styling for the web interface.

#### 14. Final Configuration Steps
```python
# Collect static files (for production)
python manage.py collectstatic
```

#### 15. Run the Server
```python
python manage.py runserver
```

#### 16. Deployment Preparation
Create the production settings
```
virtual_tryon/settings/production.py
```` 