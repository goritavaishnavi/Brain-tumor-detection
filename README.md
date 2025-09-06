# Brain Tumor Detector

## Introduction
This project aims to develop a deep learning-based brain tumor detector using MRI images. The project consists of two main parts: model training and GUI application. The model is trained using a convolutional neural network (CNN) architecture, and the GUI application allows users to upload images and predict the presence of brain tumors.

## Requirements
- Python 3.x  
- TensorFlow 2.x  
- Keras  
- NumPy  
- Pillow  
- Tkinter  
- Brain Tumor Dataset (available online or create your own)

## Installation
1. Install Python 3.x from the official Python website.  
2. Install the required libraries using pip:

```bash
pip install tensorflow numpy pillow
```

3. Clone or download the project repository.

## Dataset
The dataset should contain MRI images of brain tumors, organized into two folders: `Training` and `Testing`. You can use any publicly available dataset or create your own.

## Model Training
1. Open `brain_tumor_train.py` and update the `train_dir` variable to point to your training dataset.  
2. Run the script to train the model:

```bash
python brain_tumor_train.py
```

3. The model will be saved as `brain_tumor_detector.h5` in the project directory.

## Model Evaluation
The model’s performance will be evaluated during training. Validation accuracy will be printed at the end of each epoch.

## GUI Application
1. Ensure `brain_tumor_detector.h5` is in the same directory as the GUI script.  
2. Run the GUI script:

```bash
python brain_tumor_detector.py
```

3. The GUI will open, allowing users to upload an image and see predictions.

Here's a step-by-step execution process for the Brain Tumor Detector project:

Step 1: Install Required Libraries

1. Open a terminal or command prompt.
2. Install the required libraries using pip:

bash

pip install tensorflow numpy pillow


**Step 2: Prepare the Dataset**

1.  Collect and organize the brain tumor dataset into two folders: `Training` and `Testing`.
2.  Ensure the dataset is in a format compatible with the project (e.g., images in JPEG or PNG format).

**Step 3: Train the Model**

1.  Open the `brain_tumor_train.py` file in a text editor or IDE.
2.  Update the `train_dir` variable to point to the `Training` dataset directory.
3.  Run the script to train the model:
    bash
python brain_tumor_train.py

4. The model will be trained using the specified architecture and hyperparameters.
5. The model's performance will be evaluated during training, and the validation accuracy will be printed at the end of each epoch.

*Step 4: Save the Model*

1. After training, the model will be saved as `brain_tumor_detector.h5` in the project directory.
2. Ensure the model file is in the same directory as the GUI application script.

*Step 5: Launch the GUI Application*

1. Open the GUI application script (same as the training script with GUI code added).
2. Run the script to launch the GUI application:

bash

python brain_tumor_detector.py

3.  The GUI application will be displayed, allowing users to interact with it.

*Step 6: Upload an Image*

1.  Click the "Browse Image" button to select an MRI image.
2.  The selected image will be displayed on the GUI.

*Step 7: Predict the Presence of a Brain Tumor*

1.  Click the "Predict" button to predict the presence of a brain tumor.
2.  The model will process the image and predict the presence or absence of a brain tumor.
3.  The result will be displayed on the GUI, including the confidence level.

*Step 8: View the Results*

1.  The GUI will display the result of the prediction, including the confidence level.
2.  Users can view the results and take further action as needed.

By following these steps, you can train and use a deep learning model to detect brain tumors in MRI images using the Brain Tumor Detector project.

