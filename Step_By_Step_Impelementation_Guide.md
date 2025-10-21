# Step 1: The Foundation (Utilities)
You need to handle data and configuration before you can build or train any models.

1. **utils/config.py**
Start here. This file will manage all your project settings, like file paths, model hyperparameters (learning rate, batch size), and image dimensions. Centralizing configuration makes your project much easier to manage.

2. **utils/data_loader.py**
Next, you need to load and prepare your data. This file will contain the logic to read images and their corresponding segmentation masks from disk, apply transformations (like resizing and normalization), and prepare them in batches for the model.

3. **utils/image_processing.py**
As you build the data loader, you'll need common image functions. This file is the perfect place for helper functions that perform tasks like resizing, normalization to [0, 1], or converting between different image formats (e.g., PIL to NumPy).
